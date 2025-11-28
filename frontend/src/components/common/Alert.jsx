import React from 'react';
import { AlertCircle, CheckCircle } from 'lucide-react';

export const Alert = ({ type = 'error', message }) => {
  if (!message) return null;

  const isError = type === 'error';
  const bgColor = isError ? 'bg-red-50' : 'bg-green-50';
  const borderColor = isError ? 'border-red-200' : 'border-green-200';
  const textColor = isError ? 'text-red-800' : 'text-green-800';
  const iconColor = isError ? 'text-red-500' : 'text-green-500';
  const Icon = isError ? AlertCircle : CheckCircle;

  return (
    <div className={`mb-4 p-3 ${bgColor} border ${borderColor} rounded-lg flex items-start`}>
      <Icon className={`w-5 h-5 ${iconColor} mr-2 mt-0.5 flex-shrink-0`} />
      <span className={`text-sm ${textColor}`}>{message}</span>
    </div>
  );
};