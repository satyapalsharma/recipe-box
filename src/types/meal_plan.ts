import type { Recipe } from './recipe';

export interface MealPlan {
  id: number;
  date: string;
  meal_type: string;
  recipe_id: number;
  recipe: Recipe;
  user_id: number;
  created_at: string;
}

export interface MealPlanCreate {
  date: string;
  meal_type: string;
  recipe_id: number;
}
