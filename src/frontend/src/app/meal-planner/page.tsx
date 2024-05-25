import { MealPlanCalendar } from '@/components/meal-planner/MealPlanCalendar';
import { MealPlanForm } from '@/components/meal-planner/MealPlanForm';

export default function MealPlannerPage() {
  return (
    <div className="max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Meal Planner</h1>
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="lg:col-span-2">
          <MealPlanCalendar mealPlans={[]} />
        </div>
        <div>
          <MealPlanForm onSubmit={(date, mealType, recipeId) => console.log('Meal plan:', date, mealType, recipeId)} />
        </div>
      </div>
    </div>
  );
}
