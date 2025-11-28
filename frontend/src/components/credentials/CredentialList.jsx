import React, { useState, useEffect } from 'react';
import { Plus, Lock } from 'lucide-react';
import { useAuthContext } from '../../context/AuthContext';
import { useCredentials } from '../../hooks/useCredentials';
import { useNotification } from '../../hooks/useNotification';
import { CredentialCard } from './CredentialCard';
import { AddCredentialForm } from './AddCredentialForm';
import { Alert } from '../common/Alert';

export const CredentialList = () => {
  const [showAddForm, setShowAddForm] = useState(false);
  const { token, masterPassword, csrfToken, updateCsrfToken } = useAuthContext();
  const { error, success, showError, showSuccess } = useNotification();
  
  const {
    credentials,
    loading,
    loadCredentials,
    addCredential,
    deleteCredential,
  } = useCredentials(token, masterPassword, csrfToken, updateCsrfToken);

  useEffect(() => {
    loadCredentials();
  }, []);

  const handleAddCredential = async (credentialData) => {
    try {
      await addCredential(credentialData);
      setShowAddForm(false);
      showSuccess('Credential added successfully!');
    } catch (err) {
      showError(err.message);
    }
  };

  const handleDeleteCredential = async (credentialId) => {
    try {
      await deleteCredential(credentialId);
      showSuccess('Credential deleted successfully!');
    } catch (err) {
      showError(err.message);
    }
  };

  return (
    <div className="bg-white rounded-2xl shadow-2xl p-6">
      <div className="flex justify-between items-center mb-4">
        <h2 className="text-xl font-semibold text-gray-800">Saved Passwords</h2>
        <button
          onClick={() => setShowAddForm(!showAddForm)}
          disabled={loading}
          className="flex items-center px-4 py-2 bg-gradient-to-r from-slate-600 to-gray-700 text-white rounded-lg hover:from-slate-700 hover:to-gray-800 transition-all disabled:opacity-50"
        >
          <Plus className="w-4 h-4 mr-2" />
          Add Password
        </button>
      </div>

      <Alert type="error" message={error} />
      <Alert type="success" message={success} />

      {showAddForm && (
        <AddCredentialForm
          onSubmit={handleAddCredential}
          onCancel={() => setShowAddForm(false)}
          loading={loading}
        />
      )}

      {credentials.length === 0 ? (
        <div className="text-center py-12 text-gray-500">
          <Lock className="w-16 h-16 mx-auto mb-4 opacity-30" />
          <p className="text-lg">No passwords saved yet</p>
          <p className="text-sm">Click "Add Password" to get started</p>
        </div>
      ) : (
        <div className="space-y-3">
          {credentials.map((credential) => (
            <CredentialCard
              key={credential.id}
              credential={credential}
              onDelete={handleDeleteCredential}
              loading={loading}
            />
          ))}
        </div>
      )}
    </div>
  );
};