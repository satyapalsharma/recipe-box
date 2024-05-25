import { ShoppingListItem } from '@/types/shopping_list';

interface ShoppingListProps {
  items: ShoppingListItem[];
  onTogglePurchase: (id: number) => void;
  onDelete: (id: number) => void;
}

export function ShoppingList({ items, onTogglePurchase, onDelete }: ShoppingListProps) {
  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <h3 className="text-xl font-semibold mb-4">Shopping List</h3>
      {items.length === 0 ? (
        <p className="text-gray-500">No items in shopping list.</p>
      ) : (
        <ul className="space-y-2">
          {items.map((item) => (
            <li 
              key={item.id} 
              className={`flex items-center justify-between p-3 rounded ${
                item.is_purchased ? 'bg-green-50 line-through text-gray-500' : 'bg-gray-50'
              }`}
            >
              <div className="flex items-center gap-3">
                <input
                  type="checkbox"
                  checked={item.is_purchased}
                  onChange={() => onTogglePurchase(item.id)}
                  className="h-5 w-5 text-primary-600 rounded"
                />
                <span>
                  {item.name} - {item.quantity} {item.unit}
                </span>
              </div>
              <button
                onClick={() => onDelete(item.id)}
                className="text-red-600 hover:text-red-800"
              >
                Delete
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
