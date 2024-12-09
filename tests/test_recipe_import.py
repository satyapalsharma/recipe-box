import json
from unittest.mock import MagicMock, patch

import pytest
from bs4 import BeautifulSoup

from src.backend.services.recipe_importer import (
    FetchError,
    InvalidURLError,
    ParseError,
    _extract_heuristics,
    _extract_from_json_ld,
    _parse_json_ld,
    _validate_url,
    _fetch_html,
    import_recipe_from_url,
)


# --- _validate_url tests ---


def test_validate_url_valid_http():
    _validate_url("http://example.com")


def test_validate_url_valid_https():
    _validate_url("https://example.com/recipe")


def test_validate_url_missing_scheme():
    with pytest.raises(InvalidURLError):
        _validate_url("example.com")


def test_validate_url_missing_netloc():
    with pytest.raises(InvalidURLError):
        _validate_url("http://")


def test_validate_url_invalid_scheme():
    with pytest.raises(InvalidURLError):
        _validate_url("ftp://example.com")


# --- _fetch_html tests ---


def test_fetch_html_success():
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.text = "<html><body>Hello</body></html>"
    mock_response.raise_for_status = MagicMock()

    mock_client = MagicMock()
    mock_client.__enter__ = MagicMock(return_value=mock_client)
    mock_client.__exit__ = MagicMock(return_value=False)
    mock_client.get.return_value = mock_response

    with patch("src.backend.services.recipe_importer.httpx.Client", return_value=mock_client):
        html = _fetch_html("http://example.com")
        assert html == "<html><body>Hello</body></html>"
        mock_client.get.assert_called_once()
        call_kwargs = mock_client.get.call_args[1]
        assert call_kwargs["headers"]["User-Agent"] is not None
        assert call_kwargs["timeout"] == 10.0


def test_fetch_html_http_error():
    mock_response = MagicMock()
    mock_response.status_code = 404
    mock_response.raise_for_status.side_effect = httpx.HTTPStatusError(
        "404", request=MagicMock(), response=mock_response
    )

    mock_client = MagicMock()
    mock_client.__enter__ = MagicMock(return_value=mock_client)
    mock_client.__exit__ = MagicMock(return_value=False)
    mock_client.get.return_value = mock_response

    with patch("src.backend.services.recipe_importer.httpx.Client", return_value=mock_client):
        with pytest.raises(FetchError):
            _fetch_html("http://example.com")


def test_fetch_html_request_error():
    mock_client = MagicMock()
    mock_client.__enter__ = MagicMock(return_value=mock_client)
    mock_client.__exit__ = MagicMock(return_value=False)
    mock_client.get.side_effect = httpx.RequestError("connection failed")

    with patch("src.backend.services.recipe_importer.httpx.Client", return_value=mock_client):
        with pytest.raises(FetchError):
            _fetch_html("http://example.com")


# --- _parse_json_ld tests ---


def test_parse_json_ld_single_recipe():
    html = '<script type="application/ld+json">{"@type": "Recipe", "name": "Pancakes"}</script>'
    soup = BeautifulSoup(html, "html.parser")
    result = _parse_json_ld(soup)
    assert result == {"@type": "Recipe", "name": "Pancakes"}


def test_parse_json_ld_graph_wrapper():
    html = (
        '<script type="application/ld+json'>'
        '{"@graph": [{"@type": "WebPage", "name": "Page"}, '
        '{"@type": "Recipe", "name": "Pancakes"}]}'
        "</script>"
    )
    soup = BeautifulSoup(html, "html.parser")
    result = _parse_json_ld(soup)
    assert result == {"@type": "Recipe", "name": "Pancakes"}


def test_parse_json_ld_no_recipe():
    html = '<script type="application/ld+json'>{"@type": "WebPage", "name": "Page"}</script>'
    soup = BeautifulSoup(html, "html.parser")
    result = _parse_json_ld(soup)
    assert result is None


def test_parse_json_ld_invalid_json():
    html = '<script type="application/ld+json'>not valid json</script>'
    soup = BeautifulSoup(html, "html.parser")
    result = _parse_json_ld(soup)
    assert result is None


# --- _extract_from_json_ld tests ---


def test_extract_from_json_ld_full():
    data = {
        "@type": "Recipe",
        "name": "Chocolate Cake",
        "description": "Delicious cake",
        "recipeIngredient": ["flour", "sugar", "cocoa"],
        "recipeInstructions": [
            {"text": "Mix ingredients"},
            "Bake at 350F",
        ],
        "image": "https://example.com/cake.jpg",
        "recipeCategory": ["Dessert"],
        "keywords": "chocolate, cake, sweet",
    }
    result = _extract_from_json_ld(data)
    assert result["title"] == "Chocolate Cake"
    assert result["description"] == "Delicious cake"
    assert result["ingredients"] == ["flour", "sugar", "cocoa"]
    assert result["instructions"] == ["Mix ingredients", "Bake at 350F"]
    assert result["image_url"] == "https://example.com/cake.jpg"
    assert result["categories"] == ["Dessert"]
    assert result["tags"] == ["chocolate", "cake", "sweet"]


def test_extract_from_json_ld_image_list():
    data = {
        "@type": "Recipe",
        "name": "Test",
        "image": ["https://example.com/img1.jpg", "https://example.com/img2.jpg"],
    }
    result = _extract_from_json_ld(data)
    assert result["image_url"] == "https://example.com/img1.jpg"


def test_extract_from_json_ld_image_dict():
    data = {
        "@type": "Recipe",
        "name": "Test",
        "image": {"url": "https://example.com/img.jpg"},
    }
    result = _extract_from_json_ld(data)
    assert result["image_url"] == "https://example.com/img.jpg"


# --- _extract_heuristics tests ---


def test_extract_heuristics_basic():
    html = """
    <html>
    <head><meta name="description" content="A great recipe"></head>
    <body>
        <h1>My Recipe</h1>
        <meta property="og:image" content="https://example.com/img.jpg">
        <ul class="ingredients">
            <li>1 cup flour</li>
            <li>2 eggs</li>
        </ul>
        <ol class="instructions">
            <li>Mix flour</li>
            <li>Add eggs</li>
        </ol>
        <span class="category">Dinner</span>
        <a class="tag">Quick</a>
    </body>
    </html>
    """
    soup = BeautifulSoup(html, "html.parser")
    result = _extract_heuristics(soup)
    assert result["title"] == "My Recipe"
    assert result["description"] == "A great recipe"
    assert result["image_url"] == "https://example.com/img.jpg"
    assert result["ingredients"] == ["1 cup flour", "2 eggs"]
    assert result["instructions"] == ["Mix flour", "Add eggs"]
    assert result["categories"] == ["Dinner"]
    assert result["tags"] == ["Quick"]


def test_extract_heuristics_fallback_to_og_title():
    html = """
    <html>
    <head>
        <meta property="og:title" content="OG Title">
    </head>
    <body></body>
    </html>
    """
    soup = BeautifulSoup(html, "html.parser")
    result = _extract_heuristics(soup)
    assert result["title"] == "OG Title"


def test_extract_heuristics_no_title():
    html = "<html><body><p>No title here</p></body></html>"
    soup = BeautifulSoup(html, "html.parser")
    result = _extract_heuristics(soup)
    assert result["title"] is None


# --- import_recipe_from_url tests ---


def test_import_recipe_from_url_invalid_url():
    with pytest.raises(InvalidURLError):
        import_recipe_from_url("not-a-url")


def test_import_recipe_from_url_json_ld(httpx_mock):
    html = """
    <html><head></head><body>
    <script type="application/ld+json">
    {
        "@type": "Recipe",
        "name": "Test Recipe",
        "description": "Test desc",
        "recipeIngredient": ["salt"],
        "recipeInstructions": [{"text": "Boil water"}],
        "image": "https://example.com/img.jpg",
        "recipeCategory": "Main",
        "keywords": "fast, easy"
    }
    </script>
    </body></html>
    """
    httpx_mock.add_response(200, content=html.encode("utf-8"))

    result = import_recipe_from_url("http://example.com/recipe")
    assert result["title"] == "Test Recipe"
    assert result["ingredients"] == ["salt"]
    assert result["instructions"] == ["Boil water"]
    assert result["image_url"] == "https://example.com/img.jpg"
    assert result["categories"] == ["Main"]
    assert result["tags"] == ["fast", "easy"]


def test_import_recipe_from_url_heuristics(httpx_mock):
    html = """
    <html><head>
        <meta name="description" content="Heuristic desc">
    </head><body>
        <h1>Heuristic Title</h1>
        <ul class="ingredients"><li>Item 1</li></ul>
        <ol class="instructions"><li>Step 1</li></ol>
    </body></html>
    """
    httpx_mock.add_response(200, content=html.encode("utf-8"))

    result = import_recipe_from_url("http://example.com/recipe")
    assert result["title"] == "Heuristic Title"
    assert result["description"] == "Heuristic desc"
    assert result["ingredients"] == ["Item 1"]
    assert result["instructions"] == ["Step 1"]


def test_import_recipe_from_url_fetch_error(httpx_mock):
    httpx_mock.add_response(500)
    with pytest.raises(FetchError):
        import_recipe_from_url("http://example.com/recipe")


def test_import_recipe_from_url_parse_error(httpx_mock):
    html = "<html><body><p>No recipe here</p></body></html>"
    httpx_mock.add_response(200, content=html.encode("utf-8"))
    with pytest.raises(ParseError):
        import_recipe_from_url("http://example.com/recipe")
