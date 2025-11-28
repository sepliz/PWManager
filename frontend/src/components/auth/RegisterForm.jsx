import React, { useState } from 'react';
import { Lock } from 'lucide-react';
import { authService } from '../../services/authService';
import { useAuthContext } from '../../context/AuthContext';
import { useNotification } from '../../hooks/useNotification';
import { validatePasswordStrength } from '../../utils/passwordValidator';
import { Alert } from '../common/Alert';

export const RegisterForm = ({ onToggleMode }) => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [loading, setLoading] = useState(false);
  
  const { login } = useAuthContext();
  const { error, success, showError, showSuccess } = useNotification();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    const passwordErrors = validatePasswordStrength(password);
    if (passwordErrors.length > 0) {
      showError('Password requirements: ' + passwordErrors.join(', '));
      setLoading(false);
      return;
    }

    if (password !== confirmPassword) {
      showError('Passwords do not match');
      setLoading(false);
      return;
    }

    try {
      const data = await authService.register(email, password);
      login({
        email,
        masterPassword: password,
        token: data.access_token,
        csrfToken: data.csrf_token,
      });
      showSuccess('Account created successfully!');
    } catch (err) {
      showError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-gray-900 to-zinc-900 flex items-center justify-center p-4">
      <div className="bg-white rounded-2xl shadow-2xl p-8 w-full max-w-md">
        <div className="flex justify-center mb-6">
          <div className="bg-gradient-to-br from-slate-600 to-gray-700 p-4 rounded-full">
            <Lock className="w-12 h-12 text-white" />
          </div>
        </div>
        
        <h1 className="text-3xl font-bold text-center mb-2 text-gray-800">Secure Vault</h1>
        <p className="text-center text-gray-600 mb-6">Create your account</p>

        <Alert type="error" message={error} />
        <Alert type="success" message={success} />
        
        <form onSubmit={handleSubmit}>
          <div className="mb-4">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Email
            </label>
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent"
              placeholder="your@email.com"
              disabled={loading}
              required
            />
          </div>

          <div className="mb-4">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Master Password
            </label>
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent"
              placeholder="Enter master password"
              disabled={loading}
              required
            />
            <p className="mt-2 text-xs text-gray-500">
              Must be 12+ chars with uppercase, lowercase, number, and special character
            </p>
          </div>

          <div className="mb-6">
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Confirm Password
            </label>
            <input
              type="password"
              value={confirmPassword}
              onChange={(e) => setConfirmPassword(e.target.value)}
              className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent"
              placeholder="Confirm master password"
              disabled={loading}
              required
            />
          </div>
          
          <button
            type="submit"
            disabled={loading}
            className="w-full bg-gradient-to-r from-slate-600 to-gray-700 text-white py-3 rounded-lg font-semibold hover:from-slate-700 hover:to-gray-800 transition-all duration-200 shadow-lg disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {loading ? 'Processing...' : 'Create Account'}
          </button>

          <button
            type="button"
            onClick={onToggleMode}
            className="w-full mt-3 text-sm text-slate-600 hover:text-slate-700 font-medium"
          >
            Already have an account? Login
          </button>
        </form>
      </div>
    </div>
  );
};