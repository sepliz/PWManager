import { PASSWORD_REQUIREMENTS } from '../config/constants';

export const validatePasswordStrength = (password) => {
  const errors = [];
  
  if (password.length < PASSWORD_REQUIREMENTS.MIN_LENGTH) {
    errors.push('At least 12 characters');
  }
  if (!PASSWORD_REQUIREMENTS.UPPERCASE.test(password)) {
    errors.push('One uppercase letter');
  }
  if (!PASSWORD_REQUIREMENTS.LOWERCASE.test(password)) {
    errors.push('One lowercase letter');
  }
  if (!PASSWORD_REQUIREMENTS.DIGIT.test(password)) {
    errors.push('One number');
  }
  if (!PASSWORD_REQUIREMENTS.SPECIAL.test(password)) {
    errors.push('One special character');
  }
  
  return errors;
};

export const isPasswordValid = (password) => {
  return validatePasswordStrength(password).length === 0;
};