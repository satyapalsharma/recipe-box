import React from 'react';

export interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {
  label?: string;
  error?: string;
}

export function Input({ label, error, ...props }: InputProps): React.ReactElement {
  const input = React.createElement('input', props);
  return React.createElement('label', undefined, label, input, error && React.createElement('span', undefined, error));
}
