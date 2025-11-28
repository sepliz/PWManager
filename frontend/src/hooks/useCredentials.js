import { useState } from 'react';
import { credentialService } from '../services/credentialService';
import { authService } from '../services/authService';

export const useCredentials = (token, masterPassword, csrfToken, updateCsrfToken) => {
  const [credentials, setCredentials] = useState([]);
  const [loading, setLoading] = useState(false);

  const loadCredentials = async () => {
    if (!token || !masterPassword) return;

    setLoading(true);
    try {
      const data = await credentialService.getAll(token, masterPassword);
      setCredentials(data);
    } catch (error) {
      throw error;
    } finally {
      setLoading(false);
    }
  };

  const addCredential = async (credentialData) => {
    setLoading(true);
    try {
      const newCredential = await credentialService.create(
        token,
        masterPassword,
        { ...credentialData, csrf_token: csrfToken }
      );
      setCredentials([...credentials, newCredential]);
      await refreshCsrfToken();
      return newCredential;
    } catch (error) {
      throw error;
    } finally {
      setLoading(false);
    }
  };

  const deleteCredential = async (credentialId) => {
    setLoading(true);
    try {
      await credentialService.delete(token, credentialId, csrfToken);
      setCredentials(credentials.filter(c => c.id !== credentialId));
      await refreshCsrfToken();
    } catch (error) {
      throw error;
    } finally {
      setLoading(false);
    }
  };

  const refreshCsrfToken = async () => {
    try {
      const data = await authService.getCsrfToken(token);
      updateCsrfToken(data.csrf_token);
    } catch (error) {
      console.error('Failed to refresh CSRF token:', error);
    }
  };

  return {
    credentials,
    loading,
    loadCredentials,
    addCredential,
    deleteCredential,
  };
};