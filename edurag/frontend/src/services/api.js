import axios from 'axios'

const TOKEN_KEY = 'edurag_access_token'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000',
  headers: {
    'Content-Type': 'application/json'
  }
})

// Adjunta el token de sesion (si existe) a cada request
api.interceptors.request.use((config) => {
  const token = localStorage.getItem(TOKEN_KEY)
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// Si el backend responde 401, la sesion ya no es valida: se limpia y se
// redirige al login (evita quedarse con un token muerto en localStorage)
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401 && window.location.pathname !== '/login') {
      localStorage.removeItem(TOKEN_KEY)
      localStorage.removeItem('edurag_user')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export const authAPI = {
  login: (email, password) => api.post('/api/auth/login', { email, password }),
  register: (email, password) => api.post('/api/auth/register', { email, password })
}

export const coursesAPI = {
  getAll: () => api.get('/api/courses'),
  getById: (id) => api.get(`/api/courses/${id}`),
  getMaterials: (id) => api.get(`/api/courses/${id}/materials`),
  enroll: (studentId, courseId) => api.post('/api/enrollments', { student_id: studentId, course_id: courseId, status: 'active' })
}

export const materialsAPI = {
  getAll: () => api.get('/api/materials'),
  getById: (id) => api.get(`/api/materials/${id}`),
  getByCourse: (courseId) => api.get(`/api/courses/${courseId}/materials`),
  uploadPDF: (formData) => api.post('/api/materials/upload-pdf', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  }),
  create: (data) => api.post('/api/materials', data),
  delete: (id) => api.delete(`/api/materials/${id}`)
}

export const ragAPI = {
  query: (question, courseId = null, materialId = null) => api.post('/api/rag/query', {
    question,
    course_id: courseId,
    material_id: materialId
  }),
  health: () => api.get('/api/rag/health')
}

export const analyticsAPI = {
  getStats: () => api.get('/api/analytics/stats'),
  getDetailed: () => api.get('/api/analytics/detailed')
}

export const studentsAPI = {
  getAll: () => api.get('/api/students'),
  create: (data) => api.post('/api/students', data),
  getById: (id) => api.get(`/api/students/${id}`),
  update: (id, data) => api.put(`/api/students/${id}`, data),
  delete: (id) => api.delete(`/api/students/${id}`)
}

export default api
