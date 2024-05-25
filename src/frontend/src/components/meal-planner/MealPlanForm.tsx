import { useState } from 'react';
import { Button } from '@/components/ui/Button';
import { Input } from '@/components/ui/Input';

interface MealPlanFormProps {
  onSubmit: (date: string, meal_type: string, recipe_id: number) => void;
}

export function MealPlanForm({ onSubmit }: MealPlanFormProps) {
  const [date, setDate] = useState('');
  const [mealType, setMealType] = useState('dinner');
  const [recipeId, setRecipeId] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onSubmit(date, mealType, parseInt(recipeId));
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <Input
        label="Date"
        type="date"
        value={date}
        onChange={(e) => setDate(e.target.value)}
        required
      />
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-1">Meal Type</label>
        <select
          value={mealType}
          onChange={(e) => setMealType(e.target.value)}
          className="w-full px-3 py-2 border border-gray-300 rounded-md"
        >
          <option value="breakfast">Breakfast</option>
          <option value="lunch">Lunch</option>
          <option value="dinner">Dinner</option>
          <option value="snack">Snack</option>
        </select>
      </div>
      <Input
        label="Recipe ID"
        type="number"
        value={recipeId}
        onChange={(e) => setRecipeId(e.target.value)}
        required
      />
      <Button type="submit">Add to Meal Plan</Button>
    </form>
  );
}
