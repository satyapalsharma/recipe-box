from src.backend.services.recipe_service import RecipeService
from src.backend.utils.errors import NotFoundException

class ExportService:
    def export_pdf(self, db, recipe_id: int):
        recipe_service = RecipeService()
        recipe = recipe_service.get_by_id(db, recipe_id)
        # Stub implementation
        return {"message": f"PDF export for recipe {recipe_id} not yet implemented", "recipe_title": recipe.title}
