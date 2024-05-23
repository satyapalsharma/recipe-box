export interface ShoppingListItem {
  id: number;
  name: string;
  quantity: number;
  unit: string;
  recipe_id?: number;
  user_id: number;
  is_purchased: boolean;
  created_at: string;
}

export interface ShoppingListCreate {
  name: string;
  quantity: number;
  unit: string;
  recipe_id?: number;
}
