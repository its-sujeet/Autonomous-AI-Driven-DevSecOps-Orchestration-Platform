import axios from 'axios';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_URL,
});

// Add Authorization header to every request if token exists
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('sentinel_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const authService = {
  login: (data: FormData) => api.post('/auth/login/access-token', data),
  testToken: () => api.post('/auth/test-token'),
};

export const scanService = {
  listScans: () => api.get('/scans/'),
  createScan: (data: { target: string, scan_type: string }) => api.post('/scans/', data),
  getScan: (id: string) => api.get(`/scans/${id}`),
  getStats: () => api.get('/scans/statistics'),
  deleteScan: (id: number) => api.delete(`/scans/${id}`),
  deleteAllScans: () => api.delete('/scans/'),
  listAllFindings: () => api.get('/scans/findings/all'),
};

export default api;
