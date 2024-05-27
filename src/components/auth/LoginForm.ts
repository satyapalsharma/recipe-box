import React, { useState } from 'react';
import { authApi } from '../../lib/auth';
import type { UserLogin } from '../../types/user';
import { Button } from '../ui/Button';
import { Input } from '../ui/Input';

export function LoginForm(): React.ReactElement {
  const [formData, setFormData] = useState<UserLogin>({ username: '', password: '' });
  const [error, setError] = useState<string>('');
  const submit = async (event: React.FormEvent<HTMLFormElement>): Promise<void> => {
    event.preventDefault();
    try { const token = await authApi.login(formData); localStorage.setItem('access_token', token.access_token); }
    catch { setError('Invalid username or password'); }
  };
  return React.createElement('form', { onSubmit: submit },
    React.createElement(Input, { label: 'Username', value: formData.username, onChange: (e) => setFormData({ ...formData, username: e.target.value }), required: true }),
    React.createElement(Input, { label: 'Password', type: 'password', value: formData.password, onChange: (e) => setFormData({ ...formData, password: e.target.value }), required: true }),
    error && React.createElement('p', undefined, error), React.createElement(Button, { type: 'submit' }, 'Login'));
}
