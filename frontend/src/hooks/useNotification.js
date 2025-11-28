import { useState, useEffect } from 'react';
import { NOTIFICATION_DURATION } from '../config/constants';

export const useNotification = () => {
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  useEffect(() => {
    if (error) {
      const timer = setTimeout(() => setError(''), NOTIFICATION_DURATION);
      return () => clearTimeout(timer);
    }
  }, [error]);

  useEffect(() => {
    if (success) {
      const timer = setTimeout(() => setSuccess(''), NOTIFICATION_DURATION);
      return () => clearTimeout(timer);
    }
  }, [success]);

  const showError = (message) => setError(message);
  const showSuccess = (message) => setSuccess(message);
  const clearNotifications = () => {
    setError('');
    setSuccess('');
  };

  return {
    error,
    success,
    showError,
    showSuccess,
    clearNotifications,
  };
};