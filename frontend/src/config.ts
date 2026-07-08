// API Configuration
// This allows switching between local and ngrok URLs without breaking anything

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';

export { API_BASE_URL };
