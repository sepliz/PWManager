import { API_URL } from '../config/constants';

class ApiService {
  constructor() {
    this.baseURL = API_URL;
  }

  async request(endpoint, options = {}) {
    const url = `${this.baseURL}${endpoint}`;
    
    const config = {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
    };

    try {
      const response = await fetch(url, config);
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || 'Request failed');
      }

      return data;
    } catch (error) {
      throw error;
    }
  }

  get(endpoint, token = null, extraHeaders = {}) {
    const headers = token ? { 'Authorization': `Bearer ${token}`, ...extraHeaders } : extraHeaders;
    return this.request(endpoint, { method: 'GET', headers });
  }

  post(endpoint, body, token = null, extraHeaders = {}) {
    const headers = token ? { 'Authorization': `Bearer ${token}`, ...extraHeaders } : extraHeaders;
    return this.request(endpoint, {
      method: 'POST',
      headers,
      body: JSON.stringify(body),
    });
  }

  delete(endpoint, token = null, extraHeaders = {}) {
    const headers = token ? { 'Authorization': `Bearer ${token}`, ...extraHeaders } : extraHeaders;
    return this.request(endpoint, { method: 'DELETE', headers });
  }
}

export default new ApiService();