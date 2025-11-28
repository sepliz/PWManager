import { PASSWORD_GENERATOR_CHARSET, DEFAULT_PASSWORD_LENGTH } from '../config/constants';

export const generatePassword = (length = DEFAULT_PASSWORD_LENGTH) => {
  let password = '';
  const array = new Uint32Array(length);
  crypto.getRandomValues(array);
  
  for (let i = 0; i < length; i++) {
    password += PASSWORD_GENERATOR_CHARSET[array[i] % PASSWORD_GENERATOR_CHARSET.length];
  }
  
  return password;
};