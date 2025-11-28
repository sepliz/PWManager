import React, { useState } from 'react';
import { Key } from 'lucide-react';
import { generatePassword } from '../../utils/passwordGenerator';

export const AddCredentialForm = ({ onSubmit, onCancel, loading }) => {
  const [formData, setFormData] = useState({
    site: '',
    username: '',
    password: ''
  });

  const handleChange = (field, value) => {
    setFormData(prev => ({ ...prev, [field]: value }));
  };

  const handleGeneratePassword = () => {
    handleChange('password', generatePassword());
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!formData.site || !formData.password) return;
    onSubmit(formData);
  };

  return (
    <div className="mb-6 p-4 bg-gray-50 rounded-lg border border-gray-200">
      <form onSubmit={handleSubmit}>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Website/Service *
            </label>
            <input
              type="text"
              value={formData.site}
              onChange={(e) => handleChange('site', e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500"
              placeholder="example.com"
              disabled={loading}
              required
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Username/Email
            </label>
            <input
              type="text"
              value={formData.username}
              onChange={(e) => handleChange('username', e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500"
              placeholder="user@example.com"
              disabled={loading}
            />
          </div>
        </div>
        
        <div className="mb-4">
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Password *
          </label>
          <div className="flex gap-2">
            <input
              type="text"
              value={formData.password}
              onChange={(e) => handleChange('password', e.target.value)}
              className="flex-1 px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500"
              placeholder="Enter password"
              disabled={loading}
              required
            />
            <button
              type="button"
              onClick={handleGeneratePassword}
              disabled={loading}
              className="px-4 py-2 bg-green-500 text-white rounded-lg hover:bg-green-600 transition-colors flex items-center disabled:opacity-50"
            >
              <Key className="w-4 h-4 mr-2" />
              Generate
            </button>
          </div>
        </div>
        
        <div className="flex gap-2">
          <button
            type="submit"
            disabled={loading}
            className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 transition-colors disabled:opacity-50"
          >
            {loading ? 'Saving...' : 'Save Password'}
          </button>
          <button
            type="button"
            onClick={onCancel}
            disabled={loading}
            className="px-4 py-2 bg-gray-300 text-gray-700 rounded-lg hover:bg-gray-400 transition-colors disabled:opacity-50"
          >
            Cancel
          </button>
        </div>
      </form>
    </div>
  );
};