import React, { createContext, useState, useContext } from 'react';

const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [email, setEmail] = useState('');
  const [masterPassword, setMasterPassword] = useState('');
  const [token, setToken] = useState('');
  const [csrfToken, setCsrfToken] = useState('');

  const login = (userData) => {
    setEmail(userData.email);
    setMasterPassword(userData.masterPassword);
    setToken(userData.token);
    setCsrfToken(userData.csrfToken);
    setIsLoggedIn(true);
  };

  const logout = () => {
    setEmail('');
    setMasterPassword('');
    setToken('');
    setCsrfToken('');
    setIsLoggedIn(false);
  };

  const updateCsrfToken = (newToken) => {
    setCsrfToken(newToken);
  };

  const value = {
    isLoggedIn,
    email,
    masterPassword,
    token,
    csrfToken,
    login,
    logout,
    updateCsrfToken,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

export const useAuthContext = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuthContext must be used within AuthProvider');
  }
  return context;
};