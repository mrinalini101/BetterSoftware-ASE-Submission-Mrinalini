import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api';

// Tasks
export const getTasks = async () => {
  const response = await axios.get(`${API_BASE_URL}/tasks`);
  return response.data;
};

export const getTask = async (taskId) => {
  const response = await axios.get(`${API_BASE_URL}/tasks/${taskId}`);
  return response.data;
};

export const createTask = async (taskData) => {
  const response = await axios.post(`${API_BASE_URL}/tasks`, taskData);
  return response.data;
};

export const updateTask = async (taskId, taskData) => {
  const response = await axios.put(`${API_BASE_URL}/tasks/${taskId}`, taskData);
  return response.data;
};

export const deleteTask = async (taskId) => {
  const response = await axios.delete(`${API_BASE_URL}/tasks/${taskId}`);
  return response.data;
};

// Comments
export const getComments = async (taskId) => {
  const response = await axios.get(`${API_BASE_URL}/tasks/${taskId}/comments`);
  return response.data;
};

export const createComment = async (taskId, commentData) => {
  const response = await axios.post(`${API_BASE_URL}/tasks/${taskId}/comments`, commentData);
  return response.data;
};

export const updateComment = async (commentId, commentData) => {
  const response = await axios.put(`${API_BASE_URL}/comments/${commentId}`, commentData);
  return response.data;
};

export const deleteComment = async (commentId) => {
  const response = await axios.delete(`${API_BASE_URL}/comments/${commentId}`);
  return response.data;
};
