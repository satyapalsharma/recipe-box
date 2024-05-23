export interface Rating {
  id: number;
  value: number;
  recipe_id: number;
  user_id: number;
  created_at: string;
}

export interface RatingCreate {
  value: number;
  recipe_id: number;
}
