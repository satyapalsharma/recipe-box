# Recipe Box

A comprehensive recipe management system where users can store, organize, and share their favorite recipes. Built with a FastAPI backend and a Next.js frontend, it supports ingredient inventory, meal planning, nutritional analysis, and social interactions like commenting and rating.

---

## Features

### Core Recipe Management
- **Create, read, update, and delete recipes** — full CRUD with title, description, ingredients, instructions, prep/cook time, and servings
- **Search recipes by ingredient** — find any recipe that contains a specific ingredient
- **Recipe categories and tags** — organize recipes with custom categories and tags for easy filtering
- **Share recipes** — generate a shareable link via a unique token so anyone can view a recipe without logging in
- **Export recipe as PDF** — download a formatted PDF of any recipe
- **Import recipe from URL** — scrape and import a recipe from an external URL

### Social & Interaction
- **Rate recipes** — users can rate recipes on a 1–5 scale; average ratings are displayed on each recipe
- **Comment on recipes** — threaded comments with full create, update, and delete support
- **Favorite recipes** — bookmark favorite recipes for quick access

### Meal Planning & Shopping
- **Meal planner** — schedule recipes for specific dates and meal types (breakfast, lunch, dinner, etc.)
- **Shopping list generator** — automatically generate a consolidated shopping list from selected recipes
- **Shopping list management** — add, toggle purchased status, and delete individual items

### Nutritional Analysis
- **Nutritional calculator** — estimate calories, protein, carbs, and fat per serving based on recipe ingredients
- **Nutritional info CRUD** — store and update nutritional data per recipe

### User & Profile
- **User registration and login** — secure JWT-based authentication
- **User profiles** — view and update profile information
- **Image upload** — attach images to recipes

---

## Tech Stack

### Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.11+ | Runtime |
| FastAPI | 0.111 | Web framework |
| SQLAlchemy | 2.0 | ORM |
| PostgreSQL | 14+ | Database |
| Pydantic | 2.7 | Data validation |
| python-jose | 3.3 | JWT authentication |
| ReportLab | 4.0 | PDF generation |
| BeautifulSoup4 | 4.12 | URL scraping |
| Alembic | 1.13 | Database migrations |
| pytest | 8.3 | Testing |

### Frontend
| Technology | Version | Purpose |
|------------|---------|---------|
| Next.js | 14 | React framework |
| React | 18 | UI library |
| TypeScript | 5 | Type safety |
| Tailwind CSS | 3 | Styling |
| Prisma | 5 | ORM |
| NextAuth.js | 4 | Authentication |
| TanStack React Query | 5 | Server state |
| SWR | 2 | Data fetching |
| Axios | 1 | HTTP client |

---

## Project Structure

```
.
├── .env.example                  # Backend environment variables template
├── .github/                      # GitHub templates (issues, PRs)
├── CONTRIBUTING.md               # Contribution guidelines
├── CHANGELOG.md                  # Version history
├── LICENSE                       # MIT License
├── README.md                     # This file
├── requirements.txt              # Python dependencies
├── src/
│   ├── backend/                  # FastAPI backend
│   │   ├── main.py              # Application entry point, routers, middleware
│   │   ├── config.py            # Settings (pydantic-settings)
│   │   ├── database.py          # SQLAlchemy engine & session
│   │   ├── models/              # SQLAlchemy ORM models
│   │   │   ├── user.py
│   │   │   ├── recipe.py
│   │   │   ├── comment.py
│   │   │   ├── rating.py
│   │   │   ├── category.py
│   │   │   ├── tag.py
│   │   │   ├── meal_plan.py
│   │   │   ├── shopping_list.py
│   │   │   ├── nutritional_info.py
│   │   │   └── favorite.py
│   │   ├── schemas/             # Pydantic request/response schemas
│   │   │   ├── user.py
│   │   │   ├── recipe.py
│   │   │   ├── comment.py
│   │   │   ├── rating.py
│   │   │   ├── category.py
│   │   │   ├── tag.py
│   │   │   ├── meal_plan.py
│   │   │   ├── shopping_list.py
│   │   │   ├── nutritional_info.py
│   │   │   ├── profile.py
│   │   │   └── nutrition_response.py
│   │   ├── routes/              # API route handlers
│   │   │   ├── auth.py
│   │   │   ├── users.py
│   │   │   ├── recipes.py
│   │   │   ├── categories.py
│   │   │   ├── tags.py
│   │   │   ├── comments.py
│   │   │   ├── ratings.py
│   │   │   ├── favorites.py
│   │   │   ├── nutrition.py
│   │   │   ├── meal_plans.py
│   │   │   ├── shopping_lists.py
│   │   │   ├── export.py
│   │   │   ├── share.py
│   │   │   ├── import_data.py
│   │   │   └── upload.py
│   │   ├── services/            # Business logic layer
│   │   │   ├── auth_service.py
│   │   │   ├── user_service.py
│   │   │   ├── recipe_service.py
│   │   │   ├── comment_service.py
│   │   │   ├── rating_service.py
│   │   │   ├── favorite_service.py
│   │   │   ├── category_service.py
│   │   │   ├── tag_service.py
│   │   │   ├── meal_plan_service.py
│   │   │   ├── shopping_list_service.py
│   │   │   ├── shopping_list_generator.py
│   │   │   ├── nutrition_service.py
│   │   │   └── nutrition_calculator.py
│   │   └── utils/               # Shared utilities
│   │       ├── logger.py
│   │       ├── errors.py
│   │       └── security.py
│   └── frontend/                 # Next.js frontend
│       ├── src/
│       │   ├── types/           # TypeScript type definitions
│       │   ├── components/      # Reusable React components
│       │   ├── lib/             # Utility libraries (API client, etc.)
│       │   ├── app/             # Next.js App Router pages
│       │   ├── hooks/           # Custom React hooks
│       │   └── providers/       # Context providers
│       ├── prisma/              # Prisma schema & migrations
│       ├── package.json
│       ├── tsconfig.json
│       └── tailwind.config.ts
```

---

## Installation & Setup

### Prerequisites
- Python 3.11 or higher
- Node.js 18 or higher
- PostgreSQL 14 or higher
- npm or yarn

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/recipe-box.git
   cd recipe-box
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate      # macOS / Linux
   # or
   venv\Scripts\activate         # Windows
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and set your PostgreSQL connection string, JWT secret key, and upload settings.

5. **Create the PostgreSQL database**
   ```bash
   createdb recipe_box
   ```

6. **Run database migrations** (if using Alembic)
   ```bash
   alembic upgrade head
   ```
   Alternatively, the app will auto-create tables on first run via `init_db()`.

7. **Start the backend server**
   ```bash
   uvicorn src.backend.main:app --reload
   ```

   The API will be available at **`http://localhost:8000`**.
   Interactive API docs: **`http://localhost:8000/docs`**.

### Frontend Setup

1. **Install dependencies**
   ```bash
   cd src/frontend
   npm install
   ```

2. **Configure environment variables**
   ```bash
   cp .env.example .env.local
   ```
   Edit `.env.local` with your API URL and NextAuth secret.

3. **Start the development server**
   ```bash
   npm run dev
   ```

   The frontend will be available at **`http://localhost:3000`**.

---

## API Documentation

The backend exposes a REST API under the `/api` prefix. FastAPI auto-generates interactive documentation.

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### Key Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/auth/register` | Register a new user |
| `POST` | `/api/auth/login` | Login and receive JWT token |
| `GET` | `/api/health` | Health check |
| `GET` | `/api/recipes` | List all recipes (paginated) |
| `POST` | `/api/recipes` | Create a new recipe |
| `GET` | `/api/recipes/{id}` | Get a single recipe |
| `PUT` | `/api/recipes/{id}` | Update a recipe |
| `DELETE` | `/api/recipes/{id}` | Delete a recipe |
| `GET` | `/api/recipes/search?ingredient={name}` | Search recipes by ingredient |
| `GET` | `/api/recipes/{id}/nutrition` | Get nutritional info for a recipe |
| `POST` | `/api/comments` | Add a comment to a recipe |
| `GET` | `/api/comments/recipe/{id}` | List comments for a recipe |
| `POST` | `/api/ratings` | Rate a recipe |
| `GET` | `/api/ratings/recipe/{id}` | List ratings for a recipe |
| `POST` | `/api/favorites` | Favorite a recipe |
| `DELETE` | `/api/favorites/{id}` | Unfavorite a recipe |
| `GET` | `/api/favorites/me` | List current user's favorites |
| `POST` | `/api/meal-plans` | Create a meal plan entry |
| `GET` | `/api/meal-plans/user/{id}` | List meal plans for a user |
| `DELETE` | `/api/meal-plans/{id}` | Delete a meal plan |
| `POST` | `/api/shopping-lists` | Add a shopping list item |
| `GET` | `/api/shopping-lists/user/{id}` | List shopping items for a user |
| `POST` | `/api/shopping-lists/generate` | Generate shopping list from recipes |
| `POST` | `/api/nutrition` | Create nutritional info for a recipe |
| `GET` | `/api/nutrition/{recipe_id}` | Get nutritional info |
| `PUT` | `/api/nutrition/{recipe_id}` | Update nutritional info |
| `POST` | `/api/categories` | Create a category |
| `GET` | `/api/categories` | List all categories |
| `POST` | `/api/tags` | Create a tag |
| `GET` | `/api/tags` | List all tags |
| `POST` | `/api/upload` | Upload an image |
| `GET` | `/api/export/recipe/{id}/pdf` | Export recipe as PDF |
| `GET` | `/api/share/{token}` | View a shared recipe |
| `POST` | `/api/import/url` | Import recipe from URL |

All authenticated endpoints require a Bearer JWT token in the `Authorization` header.

---

## Usage Examples

### Register a new user

```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"username": "chef", "email": "chef@example.com", "password": "securepass123"}'
```

### Login

```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=chef&password=securepass123"
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Create a recipe

```bash
curl -X POST "http://localhost:8000/api/recipes" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Spaghetti Carbonara",
    "description": "Classic Italian pasta dish",
    "ingredients": "200g spaghetti, 100g pancetta, 2 eggs, 50g parmesan",
    "instructions": "Boil pasta. Fry pancetta. Mix eggs and parmesan. Combine all.",
    "prep_time": 10,
    "cook_time": 20,
    "servings": 4
  }'
```

### Search recipes by ingredient

```bash
curl "http://localhost:8000/api/recipes/search?ingredient=spaghetti"
```

### Rate a recipe

```bash
curl -X POST "http://localhost:8000/api/ratings" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -H "Content-Type: application/json" \
  -d '{"recipe_id": 1, "value": 5}'
```

### Generate a shopping list from recipes

```bash
curl -X POST "http://localhost:8000/api/shopping-lists/generate" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -H "Content-Type: application/json" \
  -d '{"recipe_ids": [1, 3, 5]}'
```

---

## Environment Variables

See [`.env.example`](./.env.example) for a full list of required environment variables.

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | — |
| `SECRET_KEY` | JWT signing secret (use a strong random value in production) | — |
| `ALGORITHM` | JWT signing algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | JWT token expiry time | `30` |
| `UPLOAD_DIR` | Base directory for uploaded files | `uploads` |
| `RECIPE_IMAGE_UPLOAD_DIR` | Subdirectory for recipe images | `uploads/recipes` |
| `MAX_UPLOAD_SIZE` | Maximum file upload size in bytes | `5242880` (5 MB) |

---

## Running Tests

```bash
pytest
```

---

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md) for guidelines on submitting issues and pull requests.

---

## License

This project is licensed under the MIT License. See [LICENSE](./LICENSE) for details.
