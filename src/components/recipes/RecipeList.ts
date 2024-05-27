import React from 'react';
import type { Recipe } from '../../types/recipe';

export interface RecipeListProps { recipes: Recipe[]; }
export function RecipeList({ recipes }: RecipeListProps): React.ReactElement {
  return React.createElement('div', { className: 'recipe-list' }, recipes.map((recipe) => React.createElement('article', { key: recipe.id }, recipe.title)));
}
