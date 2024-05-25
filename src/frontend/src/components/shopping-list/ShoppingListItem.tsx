import { ShoppingListItem } from '@/types/shopping_list';

interface ShoppingListItemProps {
  item: ShoppingListItem;
  onToggle: () => void;
  onDelete: () => void;
}

export function ShoppingListItemComponent({ item, onToggle, onDelete }: ShoppingListItemProps) {
  return (
    <div className={`flex items-center justify-between p-3 rounded ${item.is_purchased ? 'bg-green-50' : 'bg-gray-50'}`}>
      <div className="flex items-center gap-3">
        <input
          type="checkbox"
          checked={item.is_purchased}
          onChange={onToggle}
          className="h-5 w-5 text-primary-600 rounded"
        />
        <span className={item.is_purchased ? 'line-through text-gray-500' : ''}>
          {item.name} ({item.quantity} {item.unit})
        </span>
      </div>
      <button onClick={onDelete} className="text-red-600 hover:text-red-800">
        Remove
      </button>
    </div>
  );
}
