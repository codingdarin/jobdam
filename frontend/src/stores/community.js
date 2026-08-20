// stores/community.js
import { defineStore } from 'pinia'
import { ref } from 'vue'
import communityAPI from '@/api/community'

export const useCommunityStore = defineStore('community', () => {
  // State
  const posts = ref([])
  const currentPost = ref(null)
  const loading = ref(false)

  // 페이지네이션
  const currentPage = ref(1)
  const hasNextPage = ref(false)
  const totalCount = ref(0)

  // 필터 및 페이지 상태 저장 (뒤로가기 시 유지)
  const savedFilters = ref({
    category: '',
    ordering: ''
  })
  const savedPage = ref(1)

  // Actions
  const fetchPosts = async (params = {}, reset = true) => {
    loading.value = true
    try {
      if (reset) {
        currentPage.value = 1
      }
      const response = await communityAPI.getPosts({ ...params, page: currentPage.value })
      if (reset) {
        posts.value = response.data.results
      } else {
        posts.value = [...posts.value, ...response.data.results]
      }
      hasNextPage.value = !!response.data.next
      totalCount.value = response.data.count || 0
    } catch (error) {
      // Handle fetch posts error silently
    } finally {
      loading.value = false
    }
  }

  const fetchMorePosts = async (params = {}) => {
    if (!hasNextPage.value || loading.value) return
    currentPage.value++
    await fetchPosts(params, false)
  }

  const fetchPost = async (id) => {
    loading.value = true
    try {
      const response = await communityAPI.getPost(id)
      currentPost.value = response.data
    } catch (error) {
      // Handle fetch post error silently
    } finally {
      loading.value = false
    }
  }

  const createPost = async (formData) => {
    loading.value = true
    try {
      const response = await communityAPI.createPost(formData)

      // 게시글 목록 새로고침
      await fetchPosts()
      return response.data
    } catch (error) {
      throw error
    } finally {
      loading.value = false
    }
  }

  const deletePost = async (id) => {
    try {
      await communityAPI.deletePost(id)
      await fetchPosts()
    } catch (error) {
      // Handle delete post error silently
    }
  }

  const saveFilters = (filters) => {
    savedFilters.value = { ...filters }
  }

  const savePage = (page) => {
    savedPage.value = page
  }

  return {
    posts,
    currentPost,
    loading,
    currentPage,
    hasNextPage,
    totalCount,
    savedFilters,
    savedPage,
    fetchPosts,
    fetchMorePosts,
    fetchPost,
    createPost,
    deletePost,
    saveFilters,
    savePage
  }
})