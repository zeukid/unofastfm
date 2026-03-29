import axios from 'axios';
const API_BASE = '/api';
const apiClient = axios.create({baseURL: API_BASE, withCredentials: true});
apiClient.interceptors.response.use((response) => response, (error) => {
  if (error.response?.status === 401) window.location.href = '/';
  return Promise.reject(error);
});
export const authService = {async login() {const response = await apiClient.get('/auth/spotify/login');
    return response.data.auth_url;},
  async checkAuth() {try {const response = await apiClient.get('/auth/spotify/check');
      return response.data;} catch (error) {console.error('Error checking auth:', error);
      return {authenticated: false, user: null};}}};
export const radioService = {async getStream() {const response = await apiClient.get('/radio/stream', {responseType: 'blob'});
    return response.data;},
  async getStatus() {const response = await apiClient.get('/radio/status');
    return response.data;},
  async play() {const response = await apiClient.post('/radio/play');
    return response.data;},
  async pause() {const response = await apiClient.post('/radio/pause');
    return response.data;},
  async next() {const response = await apiClient.post('/radio/next');
    return response.data;}};
export default apiClient;
