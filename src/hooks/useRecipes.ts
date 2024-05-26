import useSWR from 'swr';
import type { Recipe } from '../types/recipe';

const fetcher = (url: string): Promise<Recipe[] | Recipe> => fetch(url).then((response) => {
  if (!response.ok) throw new Error(`Request failed: ${response.status}`);
  return response.json() as Promise<Recipe[] | Recipe>;
});

export function useRecipes() {
  const result = useSWR<Recipe[]>('/api/recipes', fetcher as (url: string) => Promise<Recipe[]>);
  return { recipes: result.data, isLoading: result.isLoading, isError: result.error, mutate: result.mutate };
}

export function useRecipe(id: number) {
  const result = useSWR<Recipe>(id ? `/api/recipes/${id}` : null, fetcher as (url: string) => Promise<Recipe>);
  return { recipe: result.data, isLoading: result.isLoading, isError: result.error };
}
