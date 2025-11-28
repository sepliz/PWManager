export const API_URL = import.meta.env.VITE_API_URL || 'https://localhost:8443/api';

export const ENDPOINTS = {
  REGISTER: '/register',
  LOGIN: '/login',
  CSRF_TOKEN: '/csrf-token',
  CREDENTIALS: '/credentials',
};

export const PASSWORD_REQUIREMENTS = {
  MIN_LENGTH: 12,
  UPPERCASE: /[A-Z]/,
  LOWERCASE: /[a-z]/,
  DIGIT: /[0-9]/,
  SPECIAL: /[!@#$%^&*()_+=\[\]{};:,.<>?/\\|`~\-]/,
};

export const NOTIFICATION_DURATION = 5000;
export const COPY_FEEDBACK_DURATION = 2000;

export const PASSWORD_GENERATOR_CHARSET = 
  'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]{}|;:,.<>?';

export const DEFAULT_PASSWORD_LENGTH = 16;