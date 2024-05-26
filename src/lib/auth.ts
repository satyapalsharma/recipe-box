import type { AuthToken, User, UserCreate, UserLogin } from '../types/user';

const request = async <T,>(path: string, init?: RequestInit): Promise<T> => {
  const response = await fetch(path, init);
  if (!response.ok) throw new Error(`Request failed: ${response.status}`);
  return response.json() as Promise<T>;
};

export const authApi = {
  login: (credentials: UserLogin): Promise<AuthToken> => request<AuthToken>('/auth/login', { method: 'POST', body: new URLSearchParams(credentials) }),
  register: (user: UserCreate): Promise<User> => request<User>('/auth/register', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(user) }),
  getCurrentUser: (): Promise<User> => request<User>('/auth/me'),
};
