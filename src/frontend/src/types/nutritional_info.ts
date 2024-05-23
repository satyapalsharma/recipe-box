export interface NutritionalInfo {
  id: number;
  recipe_id: number;
  calories?: number;
  protein?: number;
  carbohydrates?: number;
  fat?: number;
  fiber?: number;
  sugar?: number;
  sodium?: number;
  created_at: string;
  updated_at: string;
}
