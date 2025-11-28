import React, { useState } from 'react';
import { AuthProvider, useAuthContext } from './context/AuthContext';
import { LoginForm } from './components/auth/LoginForm';
import { RegisterForm } from './components/auth/RegisterForm';
import { Navbar } from './components/layout/Navbar';
import { CredentialList } from './components/credentials/CredentialList';

const AppContent = () => {
  const [isRegistering, setIsRegistering] = useState(false);
  const { isLoggedIn } = useAuthContext();

  const toggleMode = () => setIsRegistering(!isRegistering);

  if (!isLoggedIn) {
    return isRegistering ? (
      <RegisterForm onToggleMode={toggleMode} />
    ) : (
      <LoginForm onToggleMode={toggleMode} />
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-gray-900 to-zinc-900 p-4">
      <div className="max-w-5xl mx-auto">
        <Navbar />
        <CredentialList />
      </div>
    </div>
  );
};

function App() {
  return (
    <AuthProvider>
      <AppContent />
    </AuthProvider>
  );
}

export default App;