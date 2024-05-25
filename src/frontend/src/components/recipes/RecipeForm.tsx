import { useState } from 'react';
import { Recipe, RecipeCreate } from '@/types/recipe';
import { Button } from '@/components/ui/Button';
import { Input } from '@/components/ui/Input';

interface RecipeFormProps {
  recipe?: Recipe;
  onSubmit: (data: RecipeCreate) => void;
  isLoading?: boolean;
}

export function RecipeForm({ recipe, onSubmit, isLoading }: RecipeFormProps) {
  const [formData, setFormData] = useState<RecipeCreate>({
    title: recipe?.title || '',
    description: recipe?.description || '',
    instructions: recipe?.instructions || '',
    prep_time: recipe?.prep_time,
    cook_time: recipe?.cook_time,
    servings: recipe?.servings,
    difficulty: recipe?.difficulty,
    image_url: recipe?.image_url || '',
    source_url: recipe?.source_url || '',
    category_ids: recipe?.categories.map(c => c.id) || [],
    tag_ids: recipe?.tags.map(t => t.id) || [],
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onSubmit(formData);
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      <Input
        label="Title"
        value={formData.title}
        onChange={(e) => setFormData({ ...formData, title: e.target.value })}
        required
      />
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-1">
          Description
        </label>
        <textarea
          className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-primary-500 focus:border-primary-500"
          rows={3}
          value={formData.description}
          onChange={(e) => setFormData({ ...formData, description: e.target.value })}
        />
      </div>
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-1">
          Instructions
        </label>
        <textarea
          className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-primary-500 focus:border-primary-500"
          rows={6}
          value={formData.instructions}
          onChange={(e) => setFormData({ ...formData, instructions: e.target.value })}
          required
        />
      </div>
      <div className="grid grid-cols-3 gap-4">
        <Input
          label="Prep Time (min)"
          type="number"
          value={formData.prep_time || ''}
          onChange={(e) => setFormData({ ...formData, prep_time: e.target.value ? parseInt(e.target.value) : undefined })}
        />
        <Input
          label="Cook Time (min)"
          type="number"
          value={formData.cook_time || ''}
          onChange={(e) => setFormData({ ...formData, cook_time: e.target.value ? parseInt(e.target.value) : undefined })}
        />
        <Input
          label="Servings"
          type="number"
          value={formData.servings || ''}
          onChange={(e) => setFormData({ ...formData, servings: e.target.value ? parseInt(e.target.value) : undefined })}
        />
      </div>
      <Button type="submit" isLoading={isLoading}>
        {recipe ? 'Update Recipe' : 'Create Recipe'}
      </Button>
    </form>
  );
}
