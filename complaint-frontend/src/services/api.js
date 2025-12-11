import axios from 'axios'

const api = axios.create({
  baseURL: 'http://127.0.0.1:8000/api/',
})

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

export const registerUser = (data) => api.post('register/', data)
export const loginUser = (data) => api.post('login/', data)
export const getUserProfile = (id) => api.get(`profile/${id}/`)
export const updateUserProfile = (id, data) => api.put(`profile/${id}/`, data)
export const getCategories = () => api.get('categories/')
export const createComplaint = (data) => api.post('complaints/', data)
export const getUserComplaints = (userId) => api.get(`complaints/user/${userId}/`)
export const sendContact = (data) => api.post('contact/', data)

export default api
