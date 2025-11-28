import React from 'react';
import { Lock, LogOut } from 'lucide-react';
import { useAuthContext } from '../../context/AuthContext';

export const Navbar = () => {
  const { email, logout } = useAuthContext();

  const handleLogout = () => {
    logout();
  };

  return (
    <div className="bg-white rounded-2xl shadow-2xl p-6 mb-6">
      <div className="flex justify-between items-center">
        <div className="flex items-center">
          <Lock className="w-8 h-8 text-slate-600 mr-3" />
          <div>
            <h1 className="text-2xl font-bold text-gray-800">Secure Vault</h1>
            <p className="text-sm text-gray-600">{email}</p>
          </div>
        </div>
        <button
          onClick={handleLogout}
          className="flex items-center px-4 py-2 text-red-600 hover:bg-red-50 rounded-lg transition-colors"
        >
          <LogOut className="w-4 h-4 mr-2" />
          Logout
        </button>
      </div>
    </div>
  );
};