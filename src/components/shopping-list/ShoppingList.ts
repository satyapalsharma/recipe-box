import React from 'react';
import type { ShoppingListItem } from '../../types/shopping_list';

export interface ShoppingListProps { items: ShoppingListItem[]; onTogglePurchase: (id: number) => void; onDelete: (id: number) => void; }
export function ShoppingList({ items, onTogglePurchase, onDelete }: ShoppingListProps): React.ReactElement {
  return React.createElement('ul', undefined, items.map((item) => React.createElement('li', { key: item.id }, React.createElement('input', { type: 'checkbox', checked: item.is_purchased, onChange: () => onTogglePurchase(item.id) }), `${item.name} - ${item.quantity} ${item.unit}`, React.createElement('button', { onClick: () => onDelete(item.id) }, 'Delete')));
}
