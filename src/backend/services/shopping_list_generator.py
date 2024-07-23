import re
from sqlalchemy.orm import Session
from src.backend.models.recipe import Recipe
from src.backend.utils.errors import NotFoundException

# Common cooking units for parsing
KNOWN_UNITS = {
    'cup', 'cups', 'tsp', 'teaspoon', 'teaspoons', 'tbsp', 'tablespoon', 'tablespoons',
    'oz', 'ounce', 'ounces', 'lb', 'lbs', 'pound', 'pounds', 'g', 'gram', 'grams',
    'kg', 'kilogram', 'kilograms', 'ml', 'milliliter', 'milliliters', 'l', 'liter', 'liters',
    'pinch', 'dash', 'clove', 'cloves', 'piece', 'pieces', 'can', 'cans', 'bunch',
    'stalk', 'stalks', 'leaf', 'leaves', 'strip', 'strips', 'slice', 'slices', 'whole',
    'packet', 'packets', 'bag', 'bags', 'box', 'boxes', 'jar', 'jars', 'bottle',
    'bottles', 'stick', 'sticks', 'sprig', 'sprigs', 'handful', 'handfuls', 'sheet',
    'sheets', 'cube', 'cubes', 'block', 'blocks', 'drop', 'drops', 'splash', 'splashes',
    'drizzle', 'drizzles', 'gr', 'grams'
}


def _parse_ingredient(ingredient_str: str):
    """
    Parse an ingredient string into (quantity, unit, name).
    Returns (None, None, ingredient_str) if parsing fails.
    """
    ingredient_str = ingredient_str.strip()
    if not ingredient_str:
        return None, None, ingredient_str

    # Try to match a leading number (integer or decimal)
    match = re.match(r'^(\d+(?:\.\d+)?)\s*(.*)$', ingredient_str)
    if not match:
        # No leading number - unparseable
        return None, None, ingredient_str

    quantity = float(match.group(1))
    rest = match.group(2).strip()

    if not rest:
        # Just a number, no name
        return quantity, "", ""

    # Try to split rest into unit and name
    # Check if the first word is a known unit
    first_word = rest.split()[0].lower()
    if first_word in KNOWN_UNITS:
        unit = rest.split()[0]
        name = rest[len(rest.split()[0]):].strip()
        return quantity, unit, name

    # No known unit found - treat whole rest as name
    return quantity, "", rest


def _normalize_name(name: str) -> str:
    """Normalize ingredient name for grouping."""
    return name.strip().lower()


class ShoppingListGeneratorService:
    def generate(self, db: Session, recipe_ids: list[int]) -> list[dict]:
        """
        Generate a consolidated shopping list from the given recipe IDs.
        """
        if not recipe_ids:
            return []

        # Fetch all recipes
        recipes = db.query(Recipe).filter(Recipe.id.in_(recipe_ids)).all()
        found_ids = {r.id for r in recipes}

        # Check for invalid recipe IDs
        missing_ids = set(recipe_ids) - found_ids
        if missing_ids:
            raise NotFoundException(f"Recipe(s) with id(s): {', '.join(map(str, sorted(missing_ids)))}")

        # Collect all ingredients with their parsed components
        parsed_ingredients = []
        for recipe in recipes:
            if not recipe.ingredients:
                continue
            for ingredient_str in recipe.ingredients:
                quantity, unit, name = _parse_ingredient(ingredient_str)
                parsed_ingredients.append({
                    'original': ingredient_str,
                    'quantity': quantity,
                    'unit': unit,
                    'name': name,
                    'normalized_name': _normalize_name(name) if name else ""
                })

        # Group by normalized name
        from collections import defaultdict
        groups = defaultdict(list)
        for item in parsed_ingredients:
            groups[item['normalized_name']].append(item)

        result = []
        for normalized_name, items in groups.items():
            if not normalized_name:
                # Items with no parseable name - deduplicate by original string
                seen = set()
                for item in items:
                    if item['original'] not in seen:
                        seen.add(item['original'])
                        result.append({
                            'name': item['original'],
                            'quantity': None,
                            'unit': None
                        })
                continue

            # Try to merge items with same name
            # First, group by unit within the name group
            unit_groups = defaultdict(list)
            for item in items:
                unit_groups[item['unit'].lower() if item['unit'] else ""].append(item)

            for unit, unit_items in unit_groups.items():
                # Check if all items in this unit group have parseable quantities
                all_have_quantity = all(i['quantity'] is not None for i in unit_items)
                all_have_same_unit = len(set(i['unit'] for i in unit_items)) == 1

                if all_have_quantity and all_have_same_unit:
                    # Sum quantities
                    total_quantity = sum(i['quantity'] for i in unit_items)
                    result.append({
                        'name': unit_items[0]['name'],
                        'quantity': total_quantity,
                        'unit': unit_items[0]['unit']
                    })
                else:
                    # Deduplicate by original string for items without parseable quantities
                    # or with differing units
                    seen = set()
                    for item in unit_items:
                        key = (item['original'], item['unit'])
                        if key not in seen:
                            seen.add(key)
                            if item['quantity'] is not None:
                                result.append({
                                    'name': item['name'],
                                    'quantity': item['quantity'],
                                    'unit': item['unit']
                                })
                            else:
                                result.append({
                                    'name': item['original'],
                                    'quantity': None,
                                    'unit': None
                                })

        return result
