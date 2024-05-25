import { RecipeList } from '@/components/recipes/RecipeList';
import { useRecipes } from '@/hooks/useRecipes';

export default function RecipesPage() {
  const { recipes, isLoading } = useRecipes();

  if (isLoading) {
    return <div className="text-center py-12">Loading recipes...</div>;
  }

  return (
    <div className="max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Recipes</h1>
      <RecipeList recipes={recipes || []} />
    </div>
  );
}
