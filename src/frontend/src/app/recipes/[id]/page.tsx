import { notFound } from 'next/navigation';
import { CommentSection } from '@/components/comments/CommentSection';

interface RecipePageProps {
  params: { id: string };
}

export default function RecipePage({ params }: RecipePageProps) {
  const recipeId = parseInt(params.id);
  
  if (isNaN(recipeId)) {
    notFound();
  }

  return (
    <div className="max-w-4xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Recipe Details</h1>
      <div className="bg-white rounded-lg shadow-md p-6 mb-8">
        <p className="text-gray-500">Recipe ID: {recipeId}</p>
        <p className="text-gray-500 mt-2">Full recipe details will be displayed here.</p>
      </div>
      <CommentSection 
        comments={[]} 
        onSubmit={(content) => console.log('Comment:', content)} 
      />
    </div>
  );
}
