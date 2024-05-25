import useSWR from 'swr';
import { MealPlan } from '@/types/meal_plan';

const fetcher = (url: string) => fetch(url).then((res) => res.json());

export function useMealPlans(userId: number) {
  const { data, error, isLoading, mutate } = useSWR<MealPlan[]>(
    userId ? `/api/meal-plans?user_id=${userId}` : null,
    fetcher
  );
  
  return {
    mealPlans: data,
    isLoading,
    isError: error,
    mutate,
  };
}
