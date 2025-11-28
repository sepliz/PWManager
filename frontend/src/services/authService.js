import api from './api';
import { ENDPOINTS } from '../config/constants';

export const authService = {
  async register(email, password) {
    return await api.post(ENDPOINTS.REGISTER, { email, password });
  },

  async login(email, password) {
    return await api.post(ENDPOINTS.LOGIN, { email, password });
  },

  async getCsrfToken(token) {
    return await api.get(ENDPOINTS.CSRF_TOKEN, token);
  },
};