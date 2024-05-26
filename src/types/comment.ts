import type { User } from './user';

export interface Comment {
  id: number;
  content: string;
  recipe_id: number;
  user_id: number;
  user: User;
  created_at: string;
  updated_at: string;
}

export interface CommentCreate {
  content: string;
  recipe_id: number;
}
