// api/job.js
import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'

const jobAPI = {
  // 채용공고 목록 조회
  getJobs(params = {}) {
    return axios.get(`${API_URL}/policies/jobs/`, { params })
  },

  // 채용공고 상세 조회
  getJob(id) {
    return axios.get(`${API_URL}/policies/jobs/${id}/`)
  },

  // 규칙 기반 추천 채용공고
  getRecommendedJobs() {
    const token = localStorage.getItem('token')
    return axios.get(`${API_URL}/policies/jobs/recommend/`, {
      headers: { Authorization: `Token ${token}` }
    })
  },

  // AI 기반 추천 채용공고
  getAIRecommendedJobs() {
    const token = localStorage.getItem('token')
    return axios.get(`${API_URL}/policies/jobs/ai-recommend/`, {
      headers: { Authorization: `Token ${token}` }
    })
  },

  // 북마크 추가
  addBookmark(jobId) {
    const token = localStorage.getItem('token')
    return axios.post(`${API_URL}/policies/jobs/${jobId}/bookmark/`, {}, {
      headers: { Authorization: `Token ${token}` }
    })
  },

  // 북마크 삭제
  removeBookmark(jobId) {
    const token = localStorage.getItem('token')
    return axios.delete(`${API_URL}/policies/jobs/${jobId}/bookmark/`, {
      headers: { Authorization: `Token ${token}` }
    })
  },

  // 내 북마크 목록
  getMyBookmarks() {
    const token = localStorage.getItem('token')
    return axios.get(`${API_URL}/policies/job-bookmarks/`, {
      headers: { Authorization: `Token ${token}` }
    })
  }
}

export default jobAPI
