import api from './api';
import { ENDPOINTS } from '../config/constants';

export const credentialService = {
  async getAll(token, masterPassword) {
    return await api.get(
      ENDPOINTS.CREDENTIALS,
      token,
      { 'X-Master-Password': masterPassword }
    );
  },

  async create(token, masterPassword, credentialData) {
    return await api.post(
      ENDPOINTS.CREDENTIALS,
      credentialData,
      token,
      { 'X-Master-Password': masterPassword }
    );
  },

  async delete(token, credentialId, csrfToken) {
    return await api.delete(
      `${ENDPOINTS.CREDENTIALS}/${credentialId}?csrf_token=${csrfToken}`,
      token
    );
  },
};