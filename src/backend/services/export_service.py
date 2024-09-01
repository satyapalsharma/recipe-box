from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from src.backend.services.recipe_service import RecipeService
from src.backend.utils.errors import NotFoundException

class ExportService:
    def export_pdf(self, db, recipe_id: int) -> bytes:
        recipe_service = RecipeService()
        recipe = recipe_service.get_by_id(db, recipe_id)

        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        styles = getSampleStyleSheet()
        story = []

        story.append(Paragraph(f"Recipe: {recipe.title}", styles["Title"]))
        story.append(Spacer(1, 12))

        if recipe.description:
            story.append(Paragraph(f"Description: {recipe.description}", styles["Normal"]))
            story.append(Spacer(1, 12))

        story.append(Paragraph("Instructions:", styles["Heading2"]))
        story.append(Paragraph(recipe.instructions, styles["Normal"]))
        story.append(Spacer(1, 12))

        meta_items = []
        if recipe.prep_time is not None:
            meta_items.append(f"Prep Time: {recipe.prep_time} minutes")
        if recipe.cook_time is not None:
            meta_items.append(f"Cook Time: {recipe.cook_time} minutes")
        if recipe.servings is not None:
            meta_items.append(f"Servings: {recipe.servings}")
        if recipe.difficulty:
            meta_items.append(f"Difficulty: {recipe.difficulty}")

        if meta_items:
            story.append(Paragraph("Details:", styles["Heading2"]))
            for item in meta_items:
                story.append(Paragraph(item, styles["Normal"]))
            story.append(Spacer(1, 12))

        if recipe.ingredients:
            story.append(Paragraph("Ingredients:", styles["Heading2"]))
            ingredients = recipe.ingredients
            if isinstance(ingredients, list):
                for ingredient in ingredients:
                    story.append(Paragraph(f"• {ingredient}", styles["Normal"]))
            else:
                story.append(Paragraph(str(ingredients), styles["Normal"]))

        doc.build(story)
        buffer.seek(0)
        return buffer.getvalue()
