import pytest
from sqlalchemy.orm import Session
from src.backend.models.category import Category
from src.backend.models.tag import Tag
from src.backend.models.recipe import Recipe


def _create_category(db: Session, name: str, description: str = "") -> Category:
    category = Category(name=name, description=description)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category


def _create_tag(db: Session, name: str) -> Tag:
    tag = Tag(name=name)
    db.add(tag)
    db.commit()
    db.refresh(tag)
    return tag


def _create_recipe(db: Session, title: str, category_ids: list[int] = None, tag_ids: list[int] = None) -> Recipe:
    from src.backend.services.recipe_service import RecipeService
    from src.backend.schemas.recipe import RecipeCreate

    recipe_data = RecipeCreate(
        title=title,
        description=f"Description for {title}",
        instructions=f"Instructions for {title}",
        category_ids=category_ids or [],
        tag_ids=tag_ids or [],
    )
    return RecipeService().create(db, recipe_data)


class TestRecipeFiltering:
    def test_filter_by_category_name(self, db: Session, client):
        breakfast = _create_category(db, "Breakfast")
        dinner = _create_category(db, "Dinner")

        _create_recipe(db, "Pancakes", category_ids=[breakfast.id])
        _create_recipe(db, "Steak", category_ids=[dinner.id])
        _create_recipe(db, "Omelette", category_ids=[breakfast.id])

        response = client.get("/api/v1/recipes", params={"category": "Breakfast"})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        titles = {r["title"] for r in data}
        assert titles == {"Pancakes", "Omelette"}

    def test_filter_by_category_case_insensitive(self, db: Session, client):
        breakfast = _create_category(db, "Breakfast")
        _create_recipe(db, "Pancakes", category_ids=[breakfast.id])

        response = client.get("/api/v1/recipes", params={"category": "breakfast"})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["title"] == "Pancakes"

    def test_filter_by_category_partial_match(self, db: Session, client):
        breakfast = _create_category(db, "Breakfast")
        _create_recipe(db, "Pancakes", category_ids=[breakfast.id])

        response = client.get("/api/v1/recipes", params={"category": "break"})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["title"] == "Pancakes"

    def test_filter_by_tag_name(self, db: Session, client):
        quick = _create_tag(db, "Quick")
        healthy = _create_tag(db, "Healthy")

        _create_recipe(db, "Salad", tag_ids=[healthy.id])
        _create_recipe(db, "Toast", tag_ids=[quick.id])
        _create_recipe(db, "Smoothie", tag_ids=[quick.id, healthy.id])

        response = client.get("/api/v1/recipes", params={"tag": "Quick"})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        titles = {r["title"] for r in data}
        assert titles == {"Toast", "Smoothie"}

    def test_filter_by_tag_case_insensitive(self, db: Session, client):
        quick = _create_tag(db, "Quick")
        _create_recipe(db, "Toast", tag_ids=[quick.id])

        response = client.get("/api/v1/recipes", params={"tag": "quick"})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["title"] == "Toast"

    def test_filter_by_both_category_and_tag(self, db: Session, client):
        breakfast = _create_category(db, "Breakfast")
        quick = _create_tag(db, "Quick")
        healthy = _create_tag(db, "Healthy")

        _create_recipe(db, "Pancakes", category_ids=[breakfast.id], tag_ids=[quick.id])
        _create_recipe(db, "Omelette", category_ids=[breakfast.id], tag_ids=[healthy.id])
        _create_recipe(db, "Toast", category_ids=[breakfast.id], tag_ids=[quick.id, healthy.id])
        _create_recipe(db, "Steak", category_ids=[], tag_ids=[quick.id])

        response = client.get("/api/v1/recipes", params={"category": "Breakfast", "tag": "Quick"})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        titles = {r["title"] for r in data}
        assert titles == {"Pancakes", "Toast"}

    def test_filter_with_pagination(self, db: Session, client):
        breakfast = _create_category(db, "Breakfast")
        for i in range(5):
            _create_recipe(db, f"Breakfast Item {i}", category_ids=[breakfast.id])

        # Get first page
        response = client.get("/api/v1/recipes", params={"category": "Breakfast", "limit": 2, "offset": 0})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2

        # Get second page
        response = client.get("/api/v1/recipes", params={"category": "Breakfast", "limit": 2, "offset": 2})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2

    def test_filter_non_existent_category_returns_empty(self, db: Session, client):
        _create_recipe(db, "Pancakes")

        response = client.get("/api/v1/recipes", params={"category": "NonExistent"})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 0

    def test_filter_non_existent_tag_returns_empty(self, db: Session, client):
        _create_recipe(db, "Pancakes")

        response = client.get("/api/v1/recipes", params={"tag": "NonExistent"})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 0

    def test_filter_empty_string_returns_all(self, db: Session, client):
        _create_recipe(db, "Pancakes")
        _create_recipe(db, "Steak")

        response = client.get("/api/v1/recipes", params={"category": "", "tag": ""})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2

    def test_no_filters_returns_all(self, db: Session, client):
        _create_recipe(db, "Pancakes")
        _create_recipe(db, "Steak")

        response = client.get("/api/v1/recipes")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2

    def test_response_includes_categories_and_tags(self, db: Session, client):
        breakfast = _create_category(db, "Breakfast")
        quick = _create_tag(db, "Quick")

        _create_recipe(db, "Pancakes", category_ids=[breakfast.id], tag_ids=[quick.id])

        response = client.get("/api/v1/recipes")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert len(data[0]["categories"]) == 1
        assert data[0]["categories"][0]["name"] == "Breakfast"
        assert len(data[0]["tags"]) == 1
        assert data[0]["tags"][0]["name"] == "Quick"
