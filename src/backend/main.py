import logging
import signal
import sys
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import ValidationError

from src.backend.config import Settings
from src.backend.database import init_db
from src.backend.routes import (
    auth,
    categories,
    comments,
    export,
    favorites,
    import_data,
    meal_plans,
    nutrition,
    ratings,
    recipes,
    share,
    shopping_lists,
    tags,
    upload,
    users,
)

# ── Logging ────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger(
__name__)


# ── Lifespan (replaces deprecated @on_event) ────────────────────────
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Starting Recipe API…")
    init_db()
    logger.info("Database initialised.")
    yield
    # Shutdown
    logger.info("Shutting down Recipe API.")


settings = Settings()

app = FastAPI(
    title="Recipe API",
    version="1.0.0",
    lifespan=lifespan,
)

# ── CORS middleware ────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Static files ──────────────────────────────────────────────────
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# ── Routers ───────────────────────────────────────────────────────
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(recipes.router, prefix="/api/recipes", tags=["recipes"])
app.include_router(categories.router, prefix="/api/categories", tags=["categories"])
app.include_router(tags.router, prefix="/api/tags", tags=["tags"])
app.include_router(comments.router, prefix="/api/comments", tags=["comments"])
app.include_router(ratings.router, prefix="/api/ratings", tags=["ratings"])
app.include_router(favorites.router, prefix="/api/favorites", tags=["favorites"])
app.include_router(nutrition.router, prefix="/api/nutrition", tags=["nutrition"])
app.include_router(meal_plans.router, prefix="/api/meal-plans", tags=["meal-plans"])
app.include_router(shopping_lists.router, prefix="/api/shopping-lists", tags=["shopping-lists"])
app.include_router(export.router, prefix="/api/export", tags=["export"])
app.include_router(share.router, prefix="/api/share", tags=["share"])
app.include_router(import_data.router, prefix="/api/import", tags=["import"])
app.include_router(upload.router, prefix="/api/upload", tags=["upload"])


# ── Health check ──────────────────────────────────────────────────
@app.get("/api/health")
def health_check():
    return {"status": "ok"}


# ── Global exception handlers ─────────────────────────────────────

@app.exception_handler(ValidationError)
async def validation_error_handler(request: Request, exc: ValidationError):
    logger.error("Validation error on %s %s: %s", request.method, request.url.path, exc)
    return JSONResponse(
        status_code=422,
        content={
            "detail": "Validation error",
            "errors": exc.errors(),
        },
    )


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled exception on %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error",
            "message": str(exc) if settings.DEBUG else None,
        },
    )


# ── Signal handlers (graceful shutdown) ────────────────────────────
def _handle_signal(signum, _frame):
    sig_name = signal.Signals(signum).name
    logger.info("Received %s — initiating graceful shutdown.", sig_name)
    sys.exit(0)


signal.signal(signal.SIGINT, _handle_signal)
signal.signal(signal.SIGTERM, _handle_signal)


# ── Unhandled-rejection guard (Python ≥ 3.8) ──────────────────────
import asyncio


def _handle_unhandled_exception(loop, context):
    msg = context.get("exception", context["message"])
    logger.critical("Unhandled asyncio exception: %s", msg, exc_info=msg)


asyncio.get_event_loop().set_exception_handler(_handle_unhandled_exception)
