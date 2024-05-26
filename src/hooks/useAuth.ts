import { useEffect, useState } from 'react';
import { authApi } from '../lib/auth';
import type { User } from '../types/user';

export function useAuth() {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState<boolean>(true);

  useEffect(() => {
    if (typeof window === 'undefined') return;
    if (!localStorage.getItem('access_token')) { setLoading(false); return; }
    authApi.getCurrentUser().then(setUser).catch(() => localStorage.removeItem('access_token')).finally(() => setLoading(false));
  }, []);

  const login = async (username: string, password: string): Promise<void> => {
    const token = await authApi.login({ username, password });
    localStorage.setItem('access_token', token.access_token);
    setUser(await authApi.getCurrentUser());
  };
  const logout = (): void => { localStorage.removeItem('access_token'); setUser(null); };
  return { user, loading, login, logout };
}
