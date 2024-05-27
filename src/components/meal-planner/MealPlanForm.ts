import React, { useState } from 'react';
import { Button } from '../ui/Button';
import { Input } from '../ui/Input';

export interface MealPlanFormProps { onSubmit: (date: string, meal_type: string, recipe_id: number) => void; }
export function MealPlanForm({ onSubmit }: MealPlanFormProps): React.ReactElement {
  const [date, setDate] = useState<string>(''); const [mealType, setMealType] = useState<string>('dinner'); const [recipeId, setRecipeId] = useState<string>('');
  const submit = (event: React.FormEvent<HTMLFormElement>): void => { event.preventDefault(); onSubmit(date, mealType, Number(recipeId)); };
  return React.createElement('form', { onSubmit: submit }, React.createElement(Input, { label: 'Date', type: 'date', value: date, onChange: (e) => setDate(e.target.value), required: true }), React.createElement(Input, { label: 'Recipe ID', type: 'number', value: recipeId, onChange: (e) => setRecipeId(e.target.value), required: true }), React.createElement(Button, { type: 'submit' }, 'Add to Meal Plan'));
}
