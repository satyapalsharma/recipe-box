import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.backend.database import Base, get_db
from src.backend.main import app
from src.backend.models.user import User
from src.backend.models.recipe import Recipe
from src.backend.models.comment import Comment
from src.backend.routes.auth import get_current_user


SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(scope="function")
def client():
    Base.metadata.create_all(bind=engine)
    yield TestClient(app)
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def test_user(client) -> User:
    user_data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "testpassword",
    }
    response = client.post("/auth/register", json=user_data)
    assert response.status_code == 200
    return User(**response.json())


@pytest.fixture
def test_recipe(client, test_user) -> Recipe:
    recipe_data = {
        "title": "Test Recipe",
        "description": "A test recipe",
        "instructions": "Do something",
        "prep_time": 10,
        "cook_time": 20,
        "servings": 4,
        "difficulty": "easy",
        "author_id": test_user.id,
    }
    response = client.post("/recipes/", json=recipe_data)
    assert response.status_code == 200
    return Recipe(**response.json())


@pytest.fixture
def auth_headers(client, test_user):
    login_data = {
        "username": test_user.username,
        "password": "testpassword",
    }
    response = client.post("/auth/login", data=login_data)
    assert response.status_code == 200
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_create_comment(client, test_user, test_recipe, auth_headers):
    comment_data = {
        "recipe_id": test_recipe.id,
        "content": "Great recipe!",
    }
    response = client.post("/comments/", json=comment_data, headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["content"] == "Great recipe!"
    assert data["user_id"] == test_user.id
    assert data["recipe_id"] == test_recipe.id
    assert "id" in data
    assert "created_at" in data


def test_list_comments(client, test_user, test_recipe, auth_headers):
    comment1 = {"recipe_id": test_recipe.id, "content": "First comment"}
    comment2 = {"recipe_id": test_recipe.id, "content": "Second comment"}
    client.post("/comments/", json=comment1, headers=auth_headers)
    client.post("/comments/", json=comment2, headers=auth_headers)

    response = client.get(f"/comments/recipe/{test_recipe.id}")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["content"] == "First comment"
    assert data[1]["content"] == "Second comment"
    assert data[0]["created_at"] <= data[1]["created_at"]


def test_update_comment_owner(client, test_user, test_recipe, auth_headers):
    comment_data = {"recipe_id": test_recipe.id, "content": "Original"}
    response = client.post("/comments/", json=comment_data, headers=auth_headers)
    comment_id = response.json()["id"]

    update_data = {"content": "Updated"}
    response = client.put(f"/comments/{comment_id}", json=update_data, headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["content"] == "Updated"


def test_update_comment_non_owner(client, test_user, test_recipe, auth_headers):
    comment_data = {"recipe_id": test_recipe.id, "content": "Original"}
    response = client.post("/comments/", json=comment_data, headers=auth_headers)
    comment_id = response.json()["id"]

    other_user_data = {
        "email": "other@example.com",
        "username": "otheruser",
        "password": "otherpassword",
    }
    client.post("/auth/register", json=other_user_data)
    other_login = {"username": "otheruser", "password": "otherpassword"}
    other_response = client.post("/auth/login", data=other_login)
    other_token = other_response.json()["access_token"]
    other_headers = {"Authorization": f"Bearer {other_token}"}

    update_data = {"content": "Hacked"}
    response = client.put(f"/comments/{comment_id}", json=update_data, headers=other_headers)
    assert response.status_code == 403


def test_delete_comment_owner(client, test_user, test_recipe, auth_headers):
    comment_data = {"recipe_id": test_recipe.id, "content": "To delete"}
    response = client.post("/comments/", json=comment_data, headers=auth_headers)
    comment_id = response.json()["id"]

    response = client.delete(f"/comments/{comment_id}", headers=auth_headers)
    assert response.status_code == 200

    response = client.get(f"/comments/recipe/{test_recipe.id}")
    assert len(response.json()) == 0


def test_delete_comment_non_owner(client, test_user, test_recipe, auth_headers):
    comment_data = {"recipe_id": test_recipe.id, "content": "To delete"}
    response = client.post("/comments/", json=comment_data, headers=auth_headers)
    comment_id = response.json()["id"]

    other_user_data = {
        "email": "other@example.com",
        "username": "otheruser",
        "password": "otherpassword",
    }
    client.post("/auth/register", json=other_user_data)
    other_login = {"username": "otheruser", "password": "otherpassword"}
    other_response = client.post("/auth/login", data=other_login)
    other_token = other_response.json()["access_token"]
    other_headers = {"Authorization": f"Bearer {other_token}"}

    response = client.delete(f"/comments/{comment_id}", headers=other_headers)
    assert response.status_code == 403


def test_recipe_detail_includes_comments(client, test_user, test_recipe, auth_headers):
    comment_data = {"recipe_id": test_recipe.id, "content": "Nice!"}
    client.post("/comments/", json=comment_data, headers=auth_headers)

    response = client.get(f"/recipes/{test_recipe.id}")
    assert response.status_code == 200
    data = response.json()
    assert "comments" in data
    assert len(data["comments"]) == 1
    assert data["comments"][0]["content"] == "Nice!"
    assert data["comment_count"] == 1


def test_recipe_list_includes_comment_count(client, test_user, test_recipe, auth_headers):
    comment_data = {"recipe_id": test_recipe.id, "content": "Count me"}
    client.post("/comments/", json=comment_data, headers=auth_headers)

    response = client.get("/recipes/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["comment_count"] == 1
