import React from 'react';

export interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: 'primary' | 'secondary' | 'danger';
  size?: 'sm' | 'md' | 'lg';
}

export function Button({ children, className = '', ...props }: ButtonProps): React.ReactElement {
  return React.createElement('button', { ...props, className: `rounded-md px-4 py-2 ${className}` }, children);
}
