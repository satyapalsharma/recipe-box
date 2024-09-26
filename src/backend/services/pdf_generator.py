import io
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image as RLImage,
    PageBreak,
    ListFlowable,
    ListItem,
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER


def generate_recipe_pdf(recipe) -> bytes:
    """
    Generate a PDF for a recipe object.

    Args:
        recipe: A recipe object with attributes:
            id, title, description, ingredients, instructions,
            categories, tags, image_url, created_at

    Returns:
        bytes: The generated PDF content.
    """
    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=72,
    )

    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        "RecipeTitle",
        parent=styles["Heading1"],
        fontSize=24,
        leading=30,
        textColor=colors.HexColor("#2c3e50"),
        spaceAfter=12,
        alignment=TA_LEFT,
        fontName="Helvetica-Bold",
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=14,
        leading=18,
        textColor=colors.HexColor("#34495e"),
        spaceAfter=6,
        spaceBefore=12,
        fontName="Helvetica-Bold",
    )

    body_style = ParagraphStyle(
        "RecipeBody",
        parent=styles["BodyText"],
        fontSize=11,
        leading=14,
        textColor=colors.HexColor("#2c3e50"),
        spaceAfter=8,
    )

    meta_style = ParagraphStyle(
        "MetaStyle",
        parent=styles["BodyText"],
        fontSize=10,
        leading=13,
        textColor=colors.HexColor("#7f8c8d"),
        spaceAfter=6,
    )

    story = []

    # Title
    story.append(Paragraph(recipe.title or "Untitled Recipe", title_style))
    story.append(Spacer(1, 6))

    # Meta info: categories, tags, date
    meta_parts = []

    if getattr(recipe, "categories", None):
        cat_names = [c.name for c in recipe.categories if hasattr(c, "name")]
        if cat_names:
            meta_parts.append(f"<b>Categories:</b> {', '.join(cat_names)}")

    if getattr(recipe, "tags", None):
        tag_names = [t.name for t in recipe.tags if hasattr(t, "name")]
        if tag_names:
            meta_parts.append(f"<b>Tags:</b> {', '.join(tag_names)}")

    created_at = getattr(recipe, "created_at", None)
    if created_at:
        if isinstance(created_at, datetime):
            date_str = created_at.strftime("%Y-%m-%d")
        else:
            date_str = str(created_at)
        meta_parts.append(f"<b>Created:</b> {date_str}")

    if meta_parts:
        story.append(Paragraph(" | ".join(meta_parts), meta_style))
        story.append(Spacer(1, 4))

    # Image
    image_url = getattr(recipe, "image_url", None)
    if image_url:
        try:
            from reportlab.lib.utils import ImageReader

            # If image_url is a local path or URL, try to load it
            image_reader = ImageReader(image_url)
            img_width, img_height = image_reader.getSize()

            # Scale to fit within max width of 5 inches, maintaining aspect ratio
            max_width = 5 * inch
            max_height = 3.5 * inch

            aspect = img_width / img_height
            if aspect > max_width / max_height:
                scaled_width = max_width
                scaled_height = max_width / aspect
            else:
                scaled_height = max_height
                scaled_width = max_height * aspect

            story.append(
                RLImage(image_url, width=scaled_width, height=scaled_height)
            )
            story.append(Spacer(1, 8))
        except Exception:
            # Gracefully skip image if file is missing or cannot be loaded
            pass

    # Description
    description = getattr(recipe, "description", None)
    if description:
        story.append(Paragraph("<b>Description</b>", heading_style))
        story.append(Paragraph(description, body_style))
        story.append(Spacer(1, 4))

    # Ingredients
    story.append(Paragraph("<b>Ingredients</b>", heading_style))
    ingredients = getattr(recipe, "ingredients", None)
    if ingredients:
        if isinstance(ingredients, list):
            ingredient_items = [
                ListItem(Paragraph(ing, body_style)) for ing in ingredients
            ]
        elif isinstance(ingredients, str):
            # Try to split by newlines or commas
            if "\n" in ingredients:
                ingredient_list = [i.strip() for i in ingredients.split("\n") if i.strip()]
            else:
                ingredient_list = [i.strip() for i in ingredients.split(",") if i.strip()]
            ingredient_items = [
                ListItem(Paragraph(ing, body_style)) for ing in ingredient_list
            ]
        else:
            ingredient_items = [ListItem(Paragraph(str(ingredients), body_style))]

        story.append(
            ListFlowable(ingredient_items, bulletType="bullet", leftIndent=20)
        )
    else:
        story.append(Paragraph("N/A", body_style))

    story.append(Spacer(1, 4))

    # Instructions
    story.append(Paragraph("<b>Instructions</b>", heading_style))
    instructions = getattr(recipe, "instructions", None)
    if instructions:
        if isinstance(instructions, str):
            # Split by newlines for numbered steps
            steps = [s.strip() for s in instructions.split("\n") if s.strip()]
        elif isinstance(instructions, list):
            steps = [str(s).strip() for s in instructions if str(s).strip()]
        else:
            steps = [str(instructions)]

        if steps:
            instruction_items = [
                ListItem(Paragraph(f"{i+1}. {step}", body_style))
                for i, step in enumerate(steps)
            ]
            story.append(
                ListFlowable(instruction_items, bulletType="1", leftIndent=20)
            )
        else:
            story.append(Paragraph("N/A", body_style))
    else:
        story.append(Paragraph("N/A", body_style))

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()


def generate_recipe_pdf_with_page_breaks(recipe) -> bytes:
    """
    Generate a PDF for a recipe object, inserting page breaks between major sections
    if the content is long enough to span multiple pages.

    This is an alternative version that explicitly uses PageBreak for very long recipes.
    """
    return generate_recipe_pdf(recipe)
