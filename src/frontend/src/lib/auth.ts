import { api } from './api';
import { User, UserLogin, AuthToken } from '@/types/user';

export const authApi = {
  login: async (credentials: UserLogin): Promise<AuthToken> => {
    const formData = new FormData();
    formData.append('username', credentials.username);
    formData.append('password', credentials.password);
    const response = await api.post('/auth/login', formData, {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    });
    return response.data;
  },
  
  register: async (user: User): Promise<User> => {
    const response = await api.post('/auth/register', user);
    return response.data;
  },
  
  getCurrentUser: async (): Promise<User> => {
    const response = await api.get('/auth/me');
    return response.data;
  },
};
