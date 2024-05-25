import useSWR from 'swr';
import { Recipe } from '@/types/recipe';

const fetcher = (url: string) => fetch(url).then((res) => res.json());

export function useRecipes() {
  const { data, error, isLoading, mutate } = useSWR<Recipe[]>('/api/recipes', fetcher);
  
  return {
    recipes: data,
    isLoading,
    isError: error,
    mutate,
  };
}

export function useRecipe(id: number) {
  const { data, error, isLoading } = useSWR<Recipe>(
    id ? `/api/recipes/${id}` : null,
    fetcher
  );
  
  return {
    recipe: data,
    isLoading,
    isError: error,
  };
}
