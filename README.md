# Recipe Box

A comprehensive recipe management system where users can store, organize, and share their favorite recipes. It features ingredient inventory, meal planning, nutritional analysis, and social interactions like commenting and rating.

## Tech Stack

### Backend
- Python 3.11+
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic

### Frontend
- Next.js 14
- React 18
- TypeScript 5
- Tailwind CSS 3
- Prisma 5
- NextAuth.js 4
- TanStack React Query 5
- SWR 2
- Axios 1

## Project Structure

```
src/
├── backend/                 # FastAPI backend
│   ├── main.py             # Application entry point
│   ├── config.py           # Settings and configuration
│   ├── database.py         # Database connection
│   ├── models/             # SQLAlchemy models
│   ├── schemas/            # Pydantic schemas
│   ├── routes/             # API routes
│   ├── services/           # Business logic
│   └── utils/              # Utilities (logger, errors, security)
├── frontend/               # Next.js frontend
│   ├── src/
│   │   ├── types/          # TypeScript type definitions
│   │   ├── components/     # React components
│   │   ├── lib/            # Utility libraries
│   │   ├── app/            # Next.js app directory
│   │   ├── hooks/          # Custom React hooks
│   │   └── providers/      # Context providers
│   ├── prisma/             # Prisma schema
│   ├── package.json
│   ├── tsconfig.json
│   └── tailwind.config.ts
```

## Setup Instructions

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 14+
- npm or yarn

### Backend Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

4. Run database migrations:
   ```bash
   alembic upgrade head
   ```

5. Start the backend server:
   ```bash
   uvicorn src.backend.main:app --reload
   ```

The API will be available at `http://localhost:8000`.

### Frontend Setup

1. Install dependencies:
   ```bash
   cd src/frontend
   npm install
   ```

2. Set up environment variables:
   ```bash
   cp .env.example .env.local
   # Edit .env.local with your API URL
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

The frontend will be available at `http://localhost:3000`.

## Features

- User Registration & Login
- Recipe CRUD
- Search Recipes by Ingredient
- Rate Recipes
- Shopping List Generator
- Meal Planner
- Nutritional Calculator
- User Profile
- Favorite Recipes
- Share Recipe
- Comments on Recipes
- Recipe Categories & Tags
- Image Upload for Recipes
- Export Recipe as PDF
- Import Recipe from URL

## License

MIT
