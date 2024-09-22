from fastapi import FastAPI
from .routes import auth, categories, tags, recipes, comments, favorites, meal_plans, nutrition, ratings, share, shopping_lists, upload, users

app = FastAPI(title="Recipe API", version="1.0.0")


@app.get("/health")
def health_check():
    return {"status": "ok"}


# Include routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(categories.router, prefix="/api/v1/categories", tags=["categories"])
app.include_router(tags.router, prefix="/api/v1/tags", tags=["tags"])
app.include_router(recipes.router, prefix="/api/v1/recipes", tags=["recipes"])
app.include_router(comments.router, prefix="/api/v1/comments", tags=["comments"])
app.include_router(favorites.router, prefix="/api/v1/favorites", tags=["favorites"])
app.include_router(meal_plans.router, prefix="/api/v1/meal-plans", tags=["meal-plans"])
app.include_router(nutrition.router, prefix="/api/v1/nutrition", tags=["nutrition"])
app.include_router(ratings.router, prefix="/api/v1/ratings", tags=["ratings"])
app.include_router(share.router, prefix="/api/v1/share", tags=["share"])
app.include_router(shopping_lists.router, prefix="/api/v1/shopping-lists", tags=["shopping-lists"])
app.include_router(upload.router, prefix="/api/v1/upload", tags=["upload"])
app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
