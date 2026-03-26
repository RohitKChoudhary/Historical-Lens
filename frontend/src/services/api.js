import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const newsAPI = {
  // Get feed with all categories
  getFeed: async () => {
    const response = await api.get('/feed');
    return response.data;
  },

  // Get news by category
  getNewsByCategory: async (category, limit = 10) => {
    const response = await api.get('/news', {
      params: { category, limit },
    });
    return response.data;
  },

  // Get single news by ID
  getNewsById: async (newsId) => {
    const response = await api.get(`/news/${newsId}`);
    return response.data;
  },

  // Get historical connections
  getHistoricalConnections: async (newsId) => {
    const response = await api.get(`/connect-history/${newsId}`);
    return response.data;
  },

  // Explain news with Gemini
  explainNews: async (title, summary, content) => {
    const response = await api.post('/explain', {
      title,
      summary,
      content,
    });
    return response.data;
  },
};

export default api;