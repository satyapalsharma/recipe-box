# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - 2025-01-15

### Added

- **Recipe CRUD**: Full create, read, update, and delete operations for recipes with support for ingredients, instructions, prep/cook times, and servings.
- **Categories & Tags**: Hierarchical recipe categories and flexible tagging system for organization and filtering.
- **Comments & Ratings**: Users can leave comments and star ratings (1–5) on recipes.
- **Favorites**: Authenticated users can bookmark recipes as favorites.
- **Nutrition Tracking**: Per-serving nutrition information (calories, protein, carbs, fat) stored and returned with recipes.
- **Meal Plans**: Weekly and custom meal-plan generation with recipe assignment.
- **Shopping Lists**: Auto-generated shopping lists derived from meal plans or selected recipes.
- **PDF Export**: Export recipes and meal plans to PDF using ReportLab.
- **Recipe Import**: Import recipes from external URLs via BeautifulSoup scraping.
- **Image Upload**: Upload and serve recipe images with static file mounting.
- **User Authentication**: JWT-based registration, login, and token refresh with password hashing via Passlib.
- **Share Links**: Generate time-limited shareable links for recipes.
- **Advanced Filtering**: Filter recipes by category, tag, rating, ingredients, and prep time.
- **PostgreSQL Backend**: SQLAlchemy ORM with Alembic migrations for schema versioning.
- **CORS Middleware**: Configurable cross-origin resource sharing for frontend integration.
- **Health Check**: `/api/health` endpoint for uptime monitoring.
- **Test Suite**: pytest-based integration tests covering comments, filtering, image upload, PDF export, and recipe import.

[1.0.0]: https://github.com/<your-org>/recipe-api/releases/tag/v1.0.0
