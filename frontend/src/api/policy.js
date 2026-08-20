import api from './index'

export default {
  // 정책 목록 조회
  getPolicies(params) {
    return api.get('/policies/', { params })
  },

  // 정책 상세 조회
  getPolicy(id) {
    return api.get(`/policies/${id}/`)
  },

  // 추천 정책 조회 (규칙 기반)
  getRecommendedPolicies() {
    return api.get('/policies/recommend/')
  },

  // AI 추천 정책 조회 (GPT 기반)
  getAIRecommendedPolicies() {
    return api.get('/policies/ai-recommend/')
  },

  // 북마크 추가/삭제 (같은 엔드포인트)
  addBookmark(policyId) {
    return api.post(`/policies/${policyId}/bookmark/`)
  },

  // 북마크 삭제
  removeBookmark(policyId) {
    return api.delete(`/policies/${policyId}/bookmark/`)
  },

  // 내 북마크 목록
  getMyBookmarks() {
    return api.get('/policies/bookmarks/')
  },

  // 후기 목록 조회
  getReviews(policyId) {
    return api.get(`/policies/${policyId}/reviews/`)
  },

  // 후기 작성
  createReview(policyId, reviewData) {
    return api.post(`/policies/${policyId}/reviews/`, reviewData)
  },

  // 후기 수정
  updateReview(reviewId, reviewData) {
    return api.put(`/policies/reviews/${reviewId}/`, reviewData)
  },

  // 후기 삭제
  deleteReview(reviewId) {
    return api.delete(`/policies/reviews/${reviewId}/`)
  },

  // 후기 도움이 돼요 토글
  toggleReviewLike(reviewId) {
    return api.post(`/policies/reviews/${reviewId}/like/`)
  },

  // 내 후기 목록
  getMyReviews() {
    return api.get('/policies/my-reviews/')
  }
}