import Link from 'next/link';
import { Recipe } from '@/types/recipe';
import { formatTime } from '@/lib/utils';

interface RecipeCardProps {
  recipe: Recipe;
}

export function RecipeCard({ recipe }: RecipeCardProps) {
  return (
    <Link href={`/recipes/${recipe.id}`}>
      <div className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-lg transition-shadow cursor-pointer">
        {recipe.image_url && (
          <img 
            src={recipe.image_url} 
            alt={recipe.title}
            className="w-full h-48 object-cover"
          />
        )}
        <div className="p-4">
          <h3 className="text-xl font-semibold text-gray-900 mb-2">{recipe.title}</h3>
          <p className="text-gray-600 text-sm mb-4 line-clamp-2">{recipe.description}</p>
          <div className="flex items-center text-sm text-gray-500 gap-4">
            {recipe.prep_time && (
              <span>Prep: {formatTime(recipe.prep_time)}</span>
            )}
            {recipe.cook_time && (
              <span>Cook: {formatTime(recipe.cook_time)}</span>
            )}
            {recipe.servings && (
              <span>Servings: {recipe.servings}</span>
            )}
          </div>
        </div>
      </div>
    </Link>
  );
}
