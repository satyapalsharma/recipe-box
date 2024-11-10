import json
from typing import Optional
from urllib.parse import urlparse

import httpx
from bs4 import BeautifulSoup


class RecipeImportError(Exception):
    """Base exception for recipe import errors."""


class InvalidURLError(RecipeImportError):
    """Raised when the provided URL is invalid."""


class FetchError(RecipeImportError):
    """Raised when the URL cannot be fetched."""


class ParseError(RecipeImportError):
    """Raised when recipe data cannot be parsed from the page."""


USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/124.0.0.0 Safari/537.36"
)


def _validate_url(url: str) -> None:
    parsed = urlparse(url)
    if not parsed.scheme or not parsed.netloc:
        raise InvalidURLError(f"Invalid URL: {url}")
    if parsed.scheme not in ("http", "https"):
        raise InvalidURLError(f"URL scheme must be http or https: {url}")


def _fetch_html(url: str) -> str:
    headers = {"User-Agent": USER_AGENT}
    try:
        with httpx.Client(timeout=10.0, follow_redirects=True) as client:
            response = client.get(url, headers=headers)
            response.raise_for_status()
            return response.text
    except httpx.HTTPStatusError as exc:
        raise FetchError(
            f"HTTP error {exc.response.status_code} for URL: {url}"
        ) from exc
    except httpx.RequestError as exc:
        raise FetchError(f"Failed to fetch URL: {url}") from exc


def _extract_text(element) -> Optional[str]:
    if element is None:
        return None
    text = element.get_text(separator=" ", strip=True)
    return text if text else None


def _clean_list(items: list[str]) -> list[str]:
    cleaned = []
    for item in items:
        text = item.strip()
        if text:
            cleaned.append(text)
    return cleaned


def _parse_json_ld(soup: BeautifulSoup) -> Optional[dict]:
    scripts = soup.find_all("script", type="application/ld+json")
    for script in scripts:
        try:
            data = json.loads(script.string)
        except (json.JSONDecodeError, TypeError):
            continue

        # Handle single object or list
        if isinstance(data, dict):
            candidates = [data]
        elif isinstance(data, list):
            candidates = data
        else:
            continue

        for candidate in candidates:
            if not isinstance(candidate, dict):
                continue
            # Check @graph wrapper
            if "@graph" in candidate:
                for item in candidate["@graph"]:
                    if isinstance(item, dict) and item.get("@type") == "Recipe":
                        return item
            if candidate.get("@type") == "Recipe":
                return candidate
    return None


def _extract_from_json_ld(recipe_data: dict) -> dict:
    title = recipe_data.get("name")
    description = recipe_data.get("description")

    # Ingredients
    raw_ingredients = recipe_data.get("recipeIngredient", [])
    if isinstance(raw_ingredients, list):
        ingredients = _clean_list([str(i) for i in raw_ingredients])
    else:
        ingredients = []

    # Instructions
    raw_instructions = recipe_data.get("recipeInstructions", [])
    instructions = []
    if isinstance(raw_instructions, list):
        for step in raw_instructions:
            if isinstance(step, dict):
                text = step.get("text") or step.get("name")
                if text:
                    instructions.append(text.strip())
            elif isinstance(step, str):
                instructions.append(step.strip())
    elif isinstance(raw_instructions, str):
        instructions = _clean_list([raw_instructions])

    # Image
    image = recipe_data.get("image")
    if isinstance(image, list):
        image = image[0] if image else None
    if isinstance(image, dict):
        image = image.get("url") or image.get("@id")
    image_url = str(image) if image else None

    # Categories / tags
    categories = []
    tags = []
    raw_categories = recipe_data.get("recipeCategory", [])
    if isinstance(raw_categories, list):
        categories = _clean_list([str(c) for c in raw_categories])
    elif isinstance(raw_categories, str):
        categories = _clean_list([raw_categories])

    raw_tags = recipe_data.get("keywords", "")
    if isinstance(raw_tags, str):
        # keywords may be comma-separated
        tags = _clean_list([k.strip() for k in raw_tags.split(",")])
    elif isinstance(raw_tags, list):
        tags = _clean_list([str(k) for k in raw_tags])

    return {
        "title": title,
        "description": description,
        "ingredients": ingredients,
        "instructions": instructions,
        "image_url": image_url,
        "categories": categories,
        "tags": tags,
    }


def _extract_heuristics(soup: BeautifulSoup) -> dict:
    # Title
    title = None
    if soup.h1:
        title = _extract_text(soup.h1)
    if not title:
        og_title = soup.find("meta", property="og:title")
        if og_title:
            title = og_title.get("content")

    # Description
    description = None
    meta_desc = soup.find("meta", attrs={"name": "description"})
    if meta_desc:
        description = meta_desc.get("content")
    if not description:
        og_desc = soup.find("meta", property="og:description")
        if og_desc:
            description = og_desc.get("content")

    # Image
    image_url = None
    og_image = soup.find("meta", property="og:image")
    if og_image:
        image_url = og_image.get("content")
    if not image_url:
        img_tag = soup.find("img")
        if img_tag:
            image_url = img_tag.get("src")

    # Ingredients
    ingredients = []
    ingredient_selectors = [
        "ul.ingredients li",
        "ul.ingredient-list li",
        "div.ingredients li",
        "ul.recipe-ingredients li",
        "li.ingredient",
    ]
    for selector in ingredient_selectors:
        elements = soup.select(selector)
        if elements:
            ingredients = _clean_list([_extract_text(el) or "" for el in elements])
            break

    # Instructions
    instructions = []
    instruction_selectors = [
        "ol.instructions li",
        "ol.instruction-list li",
        "div.instructions li",
        "ol.recipe-instructions li",
        "li.instruction",
        "ol li",
    ]
    for selector in instruction_selectors:
        elements = soup.select(selector)
        if elements:
            instructions = _clean_list([_extract_text(el) or "" for el in elements])
            break

    # Categories / tags
    categories = []
    tags = []
    cat_elements = soup.select("span.category, a.category, .categories a, .tags a")
    if cat_elements:
        categories = _clean_list([_extract_text(el) or "" for el in cat_elements])

    tag_elements = soup.select("a.tag, .tag, .tags span")
    if tag_elements:
        tags = _clean_list([_extract_text(el) or "" for el in tag_elements])

    return {
        "title": title,
        "description": description,
        "ingredients": ingredients,
        "instructions": instructions,
        "image_url": image_url,
        "categories": categories,
        "tags": tags,
    }


def import_recipe_from_url(url: str) -> dict:
    """
    Fetch a URL and extract recipe data.

    Args:
        url: The URL of the recipe page.

    Returns:
        A dictionary with keys: title, description, ingredients,
        instructions, image_url, categories, tags.

    Raises:
        InvalidURLError: If the URL is malformed or uses an unsupported scheme.
        FetchError: If the page cannot be fetched.
        ParseError: If recipe data cannot be extracted.
    """
    _validate_url(url)
    html = _fetch_html(url)
    soup = BeautifulSoup(html, "html.parser")

    recipe_data = None
    json_ld = _parse_json_ld(soup)
    if json_ld:
        recipe_data = _extract_from_json_ld(json_ld)

    if not recipe_data or not recipe_data.get("title"):
        recipe_data = _extract_heuristics(soup)

    if not recipe_data or not recipe_data.get("title"):
        raise ParseError("Could not extract recipe data from the page")

    # Ensure all keys exist
    return {
        "title": recipe_data.get("title") or "",
        "description": recipe_data.get("description"),
        "ingredients": recipe_data.get("ingredients") or [],
        "instructions": recipe_data.get("instructions") or [],
        "image_url": recipe_data.get("image_url"),
        "categories": recipe_data.get("categories") or [],
        "tags": recipe_data.get("tags") or [],
    }
