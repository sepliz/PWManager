import React, { useState } from 'react';
import { Eye, EyeOff, Copy, Check, Trash2 } from 'lucide-react';
import { copyToClipboard } from '../../utils/clipboard';
import { COPY_FEEDBACK_DURATION } from '../../config/constants';

export const CredentialCard = ({ credential, onDelete, loading }) => {
  const [isVisible, setIsVisible] = useState(false);
  const [copied, setCopied] = useState(false);

  const handleCopy = async () => {
    const success = await copyToClipboard(credential.password);
    if (success) {
      setCopied(true);
      setTimeout(() => setCopied(false), COPY_FEEDBACK_DURATION);
    }
  };

  const handleDelete = () => {
    if (window.confirm('Are you sure you want to delete this credential?')) {
      onDelete(credential.id);
    }
  };

  return (
    <div className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow">
      <div className="flex justify-between items-start mb-2">
        <div className="flex-1">
          <h3 className="font-semibold text-lg text-gray-800">{credential.site}</h3>
          {credential.username && (
            <p className="text-sm text-gray-600">{credential.username}</p>
          )}
        </div>
        <button
          onClick={handleDelete}
          disabled={loading}
          className="text-red-500 hover:bg-red-50 p-2 rounded-lg transition-colors disabled:opacity-50"
          title="Delete"
        >
          <Trash2 className="w-4 h-4" />
        </button>
      </div>
      
      <div className="flex items-center gap-2 mb-2">
        <input
          type={isVisible ? "text" : "password"}
          value={credential.password}
          readOnly
          className="flex-1 px-3 py-2 bg-gray-50 border border-gray-200 rounded-lg font-mono text-sm"
        />
        <button
          onClick={() => setIsVisible(!isVisible)}
          className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
          title={isVisible ? "Hide" : "Show"}
        >
          {isVisible ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
        </button>
        <button
          onClick={handleCopy}
          className="p-2 hover:bg-gray-100 rounded-lg transition-colors"
          title="Copy password"
        >
          {copied ? (
            <Check className="w-4 h-4 text-green-500" />
          ) : (
            <Copy className="w-4 h-4" />
          )}
        </button>
      </div>
      
      <p className="text-xs text-gray-400 mt-2">
        Added: {new Date(credential.created_at).toLocaleDateString()}
      </p>
    </div>
  );
};