import { MealPlan } from '@/types/meal_plan';

interface MealPlanCalendarProps {
  mealPlans: MealPlan[];
}

export function MealPlanCalendar({ mealPlans }: MealPlanCalendarProps) {
  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <h3 className="text-xl font-semibold mb-4">Meal Plan Calendar</h3>
      <p className="text-gray-500">Calendar view coming soon...</p>
      <div className="mt-4 space-y-2">
        {mealPlans.map((plan) => (
          <div key={plan.id} className="flex justify-between items-center p-2 bg-gray-50 rounded">
            <span>{plan.date}</span>
            <span className="capitalize">{plan.meal_type}</span>
            <span>{plan.recipe.title}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
