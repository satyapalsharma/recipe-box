import type { User } from './user';

export interface Recipe {
  id: number;
  title: string;
  description?: string;
  instructions: string;
  prep_time?: number;
  cook_time?: number;
  servings?: number;
  difficulty?: string;
  image_url?: string;
  source_url?: string;
  user_id: number;
  user: User;
  categories: unknown[];
  tags: unknown[];
  created_at: string;
  updated_at: string;
}

export interface RecipeCreate {
  title: string;
  description?: string;
  instructions: string;
  prep_time?: number;
  cook_time?: number;
  servings?: number;
  difficulty?: string;
  image_url?: string;
  source_url?: string;
  category_ids?: number[];
  tag_ids?: number[];
}

export type RecipeUpdate = Partial<RecipeCreate>;
