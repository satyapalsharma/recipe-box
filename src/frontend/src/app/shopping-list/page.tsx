import { ShoppingList } from '@/components/shopping-list/ShoppingList';

export default function ShoppingListPage() {
  return (
    <div className="max-w-4xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Shopping List</h1>
      <ShoppingList 
        items={[]} 
        onTogglePurchase={(id) => console.log('Toggle:', id)}
        onDelete={(id) => console.log('Delete:', id)}
      />
    </div>
  );
}
