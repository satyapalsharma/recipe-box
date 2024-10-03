import io
from datetime import datetime
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient

from src.backend.main import app
from src.backend.models.recipe import Recipe as RecipeModel
from src.backend.schemas.recipe import Recipe
from src.backend.services.pdf_generator import generate_recipe_pdf

client = TestClient(app)


# ---- Unit tests for generate_recipe_pdf ----


def _make_recipe(
    title="Test Recipe",
    description="A test description",
    ingredients=None,
    instructions=None,
    categories=None,
    tags=None,
    image_url=None,
    created_at=None,
):
    recipe = MagicMock()
    recipe.title = title
    recipe.description = description
    recipe.ingredients = ingredients
    recipe.instructions = instructions
    recipe.categories = categories or []
    recipe.tags = tags or []
    recipe.image_url = image_url
    recipe.created_at = created_at or datetime(2024, 1, 15, 10, 30, 0)
    return recipe
n
def test_generate_recipe_pdf_returns_bytes():
    recipe = _make_recipe()
    pdf_bytes = generate_recipe_pdf(recipe)
    assert isinstance(pdf_bytes, bytes)
    assert pdf_bytes.startswith(b"%PDF")


def test_generate_recipe_pdf_no_ingredients():
    recipe = _make_recipe(ingredients=None)
    pdf_bytes = generate_recipe_pdf(recipe)
    assert isinstance(pdf_bytes, bytes)
    assert b"N/A" in pdf_bytes


def test_generate_recipe_pdf_no_instructions():
    recipe = _make_recipe(instructions=None)
    pdf_bytes = generate_recipe_pdf(recipe)
    assert isinstance(pdf_bytes, bytes)
    assert b"N/A" in pdf_bytes


def test_generate_recipe_pdf_no_image():
    recipe = _make_recipe(image_url=None)
    pdf_bytes = generate_recipe_pdf(recipe)
    assert isinstance(pdf_bytes, bytes)
    # Should not raise; image section is skipped


def test_generate_recipe_pdf_with_missing_image_file():
    recipe = _make_recipe(image_url="/nonexistent/path/image.jpg")
    pdf_bytes = generate_recipe_pdf(recipe)
    assert isinstance(pdf_bytes, bytes)
    # Should gracefully skip missing image


def test_generate_recipe_pdf_with_list_ingredients():
    recipe = _make_recipe(
        ingredients=["2 cups flour", "1 cup sugar", "3 eggs"]
    )
    pdf_bytes = generate_recipe_pdf(recipe)
    assert isinstance(pdf_bytes, bytes)
    assert b"2 cups flour" in pdf_bytes
    assert b"1 cup sugar" in pdf_bytes


def test_generate_recipe_pdf_with_string_ingredients():
    recipe = _make_recipe(
        ingredients="2 cups flour\n1 cup sugar\n3 eggs"
    )
    pdf_bytes = generate_recipe_pdf(recipe)
    assert isinstance(pdf_bytes, bytes)
    assert b"2 cups flour" in pdf_bytes
    assert b"1 cup sugar" in pdf_bytes


def test_generate_recipe_pdf_with_list_instructions():
    recipe = _make_recipe(
        instructions=["Preheat oven", "Mix ingredients", "Bake for 30 minutes"]
    )
    pdf_bytes = generate_recipe_pdf(recipe)
    assert isinstance(pdf_bytes, bytes)
    assert b"Preheat oven" in pdf_bytes


def test_generate_recipe_pdf_with_string_instructions():
    recipe = _make_recipe(
        instructions="Preheat oven\nMix ingredients\nBake for 30 minutes"
    )
    pdf_bytes = generate_recipe_pdf(recipe)
    assert isinstance(pdf_bytes, bytes)
    assert b"Preheat oven" in pdf_bytes


def test_generate_recipe_pdf_with_categories_and_tags():
    cat1 = MagicMock()
    cat1.name = "Dessert"
    tag1 = MagicMock()
    tag1.name = "Easy"
    recipe = _make_recipe(categories=[cat1], tags=[tag1])
    pdf_bytes = generate_recipe_pdf(recipe)
    assert isinstance(pdf_bytes, bytes)
    assert b"Dessert" in pdf_bytes
    assert b"Easy" in pdf_bytes


def test_generate_recipe_pdf_date_format():
    recipe = _make_recipe(created_at=datetime(2024, 6, 10, 8, 0, 0))
    pdf_bytes = generate_recipe_pdf(recipe)
    assert isinstance(pdf_bytes, bytes)
    assert b"2024-06-10" in pdf_bytes


def test_generate_recipe_pdf_title():
    recipe = _make_recipe(title="Chocolate Cake")
    pdf_bytes = generate_recipe_pdf(recipe)
    assert isinstance(pdf_bytes, bytes)
    assert b"Chocolate Cake" in pdf_bytes


def test_generate_recipe_pdf_description():
    recipe = _make_recipe(description="Delicious chocolate cake")
    pdf_bytes = generate_recipe_pdf(recipe)
    assert isinstance(pdf_bytes, bytes)
    assert b"Delicious chocolate cake" in pdf_bytes


# ---- Integration tests for export endpoint ----


def test_export_recipe_pdf_endpoint_success(monkeypatch):
    """Test that the export endpoint returns a PDF response."""

    class FakeRecipeService:
        def get_by_id(self, db, recipe_id):
            recipe = MagicMock()
            recipe.title = "Test Recipe"
            recipe.description = "Test description"
            recipe.ingredients = ["flour", "sugar"]
            recipe.instructions = "Mix and bake"
            recipe.categories = []
            recipe.tags = []
            recipe.image_url = None
            recipe.created_at = datetime(2024, 1, 1)
            return recipe

    import src.backend.services.export_service as export_mod
    monkeypatch.setattr(export_mod, "RecipeService", FakeRecipeService)

    response = client.get("/api/export/recipe/1/pdf")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"
    assert response.content.startswith(b"%PDF")


def test_export_recipe_pdf_endpoint_not_found(monkeypatch):
    """Test that the export endpoint handles missing recipes gracefully."""

    class FakeRecipeService:
        def get_by_id(self, db, recipe_id):
            from src.backend.utils.errors import NotFoundException
            raise NotFoundException("Recipe not found")

    import src.backend.services.export_service as export_mod
    monkeypatch.setattr(export_mod, "RecipeService", FakeRecipeService)

    response = client.get("/api/export/recipe/999/pdf")
    assert response.status_code == 404
