import React, { useState } from 'react';
import { authApi } from '../../lib/auth';
import type { UserCreate } from '../../types/user';
import { Button } from '../ui/Button';
import { Input } from '../ui/Input';

export function RegisterForm(): React.ReactElement {
  const [formData, setFormData] = useState<UserCreate>({ email: '', username: '', password: '', full_name: '' });
  const [error, setError] = useState<string>('');
  const submit = async (event: React.FormEvent<HTMLFormElement>): Promise<void> => {
    event.preventDefault();
    try { await authApi.register(formData); } catch { setError('Registration failed. Please try again.'); }
  };
  return React.createElement('form', { onSubmit: submit },
    React.createElement(Input, { label: 'Email', type: 'email', value: formData.email, onChange: (e) => setFormData({ ...formData, email: e.target.value }), required: true }),
    React.createElement(Input, { label: 'Username', value: formData.username, onChange: (e) => setFormData({ ...formData, username: e.target.value }), required: true }),
    React.createElement(Input, { label: 'Password', type: 'password', value: formData.password, onChange: (e) => setFormData({ ...formData, password: e.target.value }), required: true }),
    error && React.createElement('p', undefined, error), React.createElement(Button, { type: 'submit' }, 'Register'));
}
