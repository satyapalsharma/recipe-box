from fastapi.responses import Response
from src.backend.services.pdf_generator import generate_recipe_pdf
from src.backend.services.recipe_service import RecipeService
from src.backend.utils.errors import NotFoundException


class ExportService:
    def export_pdf(self, db, recipe_id: int):
        recipe_service = RecipeService()
        recipe = recipe_service.get_by_id(db, recipe_id)

        pdf_bytes = generate_recipe_pdf(recipe)

        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={
                "Content-Disposition": f"attachment; filename=\"recipe_{recipe_id}.pdf\""
            },
        )
