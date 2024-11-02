from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.backend.config import settings
from src.backend.database import init_db
from src.backend.routes import auth, recipes, users, comments, ratings, categories, tags, meal_plans, shopping_lists, nutrition, upload, export, import_data, share

app = FastAPI(
    title="Recipe Box API",
    description="A comprehensive recipe management system API",
    version="1.0.0"
)


@app.on_event("startup")
def on_startup():
    init_db()


# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(recipes.router, prefix="/api/recipes", tags=["recipes"])
app.include_router(comments.router, prefix="/api/v1/comments", tags=["comments"])
app.include_router(ratings.router, prefix="/api/ratings", tags=["ratings"])
app.include_router(categories.router, prefix="/api/categories", tags=["categories"])
app.include_router(tags.router, prefix="/api/tags", tags=["tags"])
app.include_router(meal_plans.router, prefix="/api/meal-plans", tags=["meal-plans"])
app.include_router(shopping_lists.router, prefix="/api/shopping-lists", tags=["shopping-lists"])
app.include_router(nutrition.router, prefix="/api/nutrition", tags=["nutrition"])
app.include_router(upload.router, prefix="/api/upload", tags=["upload"])
app.include_router(export.router, prefix="/api/export", tags=["export"])
app.include_router(import_data.router, prefix="/api/import", tags=["import"])
app.include_router(share.router, prefix="/share", tags=["share"])

@app.get("/api/health")
def health_check():
    return {"status": "healthy", "service": "recipe-box-api"}
