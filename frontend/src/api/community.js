import api from './index'

export default {
  // 게시글 목록 조회
  getPosts(params) {
    return api.get('/community/posts/', { params })
  },

  // 게시글 상세 조회
  getPost(id) {
    return api.get(`/community/posts/${id}/`)
  },

  // 게시글 작성
  createPost(formData) {
    return api.post('/community/posts/create/', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
  },

  // 게시글 수정
  updatePost(id, formData) {
    return api.put(`/community/posts/${id}/actions/`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
  },

  // 게시글 삭제
  deletePost(id) {
    return api.delete(`/community/posts/${id}/actions/`)
  },

  // 게시글 액션 (좋아요 등)
  postActions(postId, action) {
    return api.post(`/community/posts/${postId}/actions/`, { action })
  },

  // 내가 작성한 게시글
  getMyPosts() {
    return api.get('/community/my-posts/')
  },

  // 댓글 목록 조회
  getComments(postId) {
    return api.get(`/community/posts/${postId}/comments/`)
  },

  // 댓글 작성
  createComment(postId, commentData) {
    return api.post(`/community/posts/${postId}/comments/create/`, commentData)
  },

  // 댓글 수정
  updateComment(commentId, commentData) {
    return api.put(`/community/comments/${commentId}/`, commentData)
  },

  // 댓글 삭제
  deleteComment(commentId) {
    return api.delete(`/community/comments/${commentId}/`)
  }
}