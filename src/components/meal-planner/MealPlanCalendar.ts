import React from 'react';
import type { MealPlan } from '../../types/meal_plan';

export interface MealPlanCalendarProps { mealPlans: MealPlan[]; }
export function MealPlanCalendar({ mealPlans }: MealPlanCalendarProps): React.ReactElement {
  return React.createElement('div', undefined, mealPlans.map((plan) => React.createElement('div', { key: plan.id }, `${plan.date} - ${plan.meal_type} - ${plan.recipe.title}`)));
}
