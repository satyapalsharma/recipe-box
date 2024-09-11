from src.backend.schemas.recipe import RecipeCreate
from src.backend.services.recipe_importer import import_recipe_from_url
from src.backend.services.recipe_service import RecipeService


class ImportService:
    def import_from_url(self, db, url: str):
        recipe_data = import_recipe_from_url(url)

        recipe_create = RecipeCreate(
            title=recipe_data["title"],
            description=recipe_data.get("description"),
            instructions="\n".join(recipe_data.get("instructions", [])),
            image_url=recipe_data.get("image_url"),
            source_url=url,
            ingredients=recipe_data.get("ingredients", []),
        )

        recipe_service = RecipeService()
        return recipe_service.create(db, recipe_create)
