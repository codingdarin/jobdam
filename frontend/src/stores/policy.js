// stores/policy.js
import { defineStore } from 'pinia'
import { ref } from 'vue'
import policyAPI from '@/api/policy'

export const usePolicyStore = defineStore('policy', () => {
  // State
  const policies = ref([])
  const currentPolicy = ref(null)
  const bookmarks = ref([])
  const recommendedPolicies = ref([])
  const aiRecommendedPolicies = ref([])
  const loading = ref(false)
  const aiPowered = ref(false) // AI 추천 사용 여부

  // 페이지네이션
  const currentPage = ref(1)
  const hasNextPage = ref(false)
  const totalCount = ref(0) // 전체 정책 개수

  // 필터 상태 저장 (뒤로가기 시 유지)
  const savedFilters = ref({
    category: '',
    region: '',
    keyword: ''
  })
  const savedScrollPosition = ref(0)
  const savedPage = ref(1) // 뒤로가기 시 페이지 복원용

  // Actions
  const fetchPolicies = async (params = {}, reset = true) => {
    loading.value = true
    try {
      if (reset) {
        currentPage.value = 1
      }
      const response = await policyAPI.getPolicies({ ...params, page: currentPage.value })
      if (reset) {
        policies.value = response.data.results
      } else {
        policies.value = [...policies.value, ...response.data.results]
      }
      hasNextPage.value = !!response.data.next
      totalCount.value = response.data.count || 0 // 전체 개수 저장
    } catch (error) {
      // Handle fetch policies error silently
    } finally {
      loading.value = false
    }
  }

  const fetchMorePolicies = async (params = {}) => {
    if (!hasNextPage.value || loading.value) return
    currentPage.value++
    await fetchPolicies(params, false)
  }

  const fetchPolicy = async (id) => {
    loading.value = true
    try {
      const response = await policyAPI.getPolicy(id)
      currentPolicy.value = response.data
    } catch (error) {
      // Handle fetch policy error silently
    } finally {
      loading.value = false
    }
  }

  const fetchRecommendedPolicies = async () => {
    loading.value = true
    try {
      const response = await policyAPI.getRecommendedPolicies()
      recommendedPolicies.value = response.data.results
    } catch (error) {
      // Handle fetch recommended policies error silently
      recommendedPolicies.value = []
    } finally {
      loading.value = false
    }
  }

  const fetchAIRecommendedPolicies = async () => {
    loading.value = true
    try {
      const response = await policyAPI.getAIRecommendedPolicies()
      aiRecommendedPolicies.value = response.data.results
      aiPowered.value = response.data.ai_powered || false
    } catch (error) {
      // Handle fetch AI recommended policies error silently
      aiRecommendedPolicies.value = []
      aiPowered.value = false
    } finally {
      loading.value = false
    }
  }

  const fetchBookmarks = async () => {
    try {
      const response = await policyAPI.getMyBookmarks()
      bookmarks.value = response.data.results
    } catch (error) {
      // Handle fetch bookmarks error silently
    }
  }

  const toggleBookmark = async (policyId) => {
    try {
      const isBookmarked = bookmarks.value.some(b => b.policy.id === policyId)
      if (isBookmarked) {
        await policyAPI.removeBookmark(policyId)
      } else {
        await policyAPI.addBookmark(policyId)
      }
      await fetchBookmarks()
    } catch (error) {
      // Handle toggle bookmark error silently
    }
  }

  const saveFilters = (filters) => {
    savedFilters.value = { ...filters }
  }

  const saveScrollPosition = (position) => {
    savedScrollPosition.value = position
  }

  const savePage = (page) => {
    savedPage.value = page
  }

  return {
    policies,
    currentPolicy,
    bookmarks,
    recommendedPolicies,
    aiRecommendedPolicies,
    loading,
    aiPowered,
    currentPage,
    hasNextPage,
    totalCount,
    savedFilters,
    savedScrollPosition,
    savedPage,
    fetchPolicies,
    fetchMorePolicies,
    fetchPolicy,
    fetchRecommendedPolicies,
    fetchAIRecommendedPolicies,
    fetchBookmarks,
    toggleBookmark,
    saveFilters,
    saveScrollPosition,
    savePage
  }
})
