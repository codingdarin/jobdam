// stores/job.js
import { defineStore } from 'pinia'
import { ref } from 'vue'
import jobAPI from '@/api/job'

export const useJobStore = defineStore('job', () => {
  // State
  const jobs = ref([])
  const currentJob = ref(null)
  const loading = ref(false)

  // 페이지네이션
  const currentPage = ref(1)
  const hasNextPage = ref(false)
  const totalCount = ref(0)

  // 필터 및 페이지 상태 저장 (뒤로가기 시 유지)
  const savedFilters = ref({
    employment_type: '',
    region: '',
    ordering: '',
    keyword: ''
  })
  const savedPage = ref(1)

  // 추천 관련
  const recommendedJobs = ref([])
  const aiRecommendedJobs = ref([])
  const aiPowered = ref(false)

  // 북마크
  const bookmarks = ref([])

  // Actions
  const fetchJobs = async (params = {}, reset = true) => {
    loading.value = true
    try {
      if (reset) {
        currentPage.value = 1
      }
      const response = await jobAPI.getJobs({ ...params, page: currentPage.value })
      if (reset) {
        jobs.value = response.data.results
      } else {
        jobs.value = [...jobs.value, ...response.data.results]
      }
      hasNextPage.value = !!response.data.next
      totalCount.value = response.data.count || 0
    } catch (error) {
      // Handle fetch jobs error silently
    } finally {
      loading.value = false
    }
  }

  const fetchMoreJobs = async (params = {}) => {
    if (!hasNextPage.value || loading.value) return
    currentPage.value++
    await fetchJobs(params, false)
  }

  const fetchJob = async (id) => {
    loading.value = true
    try {
      const response = await jobAPI.getJob(id)
      currentJob.value = response.data
    } catch (error) {
      // Handle fetch job error silently
    } finally {
      loading.value = false
    }
  }

  const saveFilters = (filters) => {
    savedFilters.value = { ...filters }
  }

  const savePage = (page) => {
    savedPage.value = page
  }

  const fetchRecommendedJobs = async () => {
    loading.value = true
    try {
      const response = await jobAPI.getRecommendedJobs()
      recommendedJobs.value = response.data.results || []
    } catch (error) {
      // Handle fetch recommended jobs error silently
      recommendedJobs.value = []
    } finally {
      loading.value = false
    }
  }

  const fetchAIRecommendedJobs = async () => {
    loading.value = true
    try {
      const response = await jobAPI.getAIRecommendedJobs()
      aiRecommendedJobs.value = response.data.results || []
      aiPowered.value = response.data.ai_powered || false
    } catch (error) {
      // Handle fetch AI recommended jobs error silently
      aiRecommendedJobs.value = []
      aiPowered.value = false
    } finally {
      loading.value = false
    }
  }

  const fetchBookmarks = async () => {
    try {
      const response = await jobAPI.getMyBookmarks()
      bookmarks.value = response.data || []
    } catch (error) {
      // Handle fetch job bookmarks error silently
      bookmarks.value = []
    }
  }

  const toggleBookmark = async (jobId) => {
    try {
      const isBookmarked = bookmarks.value.some(b => b.job.id === jobId)
      if (isBookmarked) {
        await jobAPI.removeBookmark(jobId)
      } else {
        await jobAPI.addBookmark(jobId)
      }
      await fetchBookmarks()
    } catch (error) {
      // Handle toggle job bookmark error silently
    }
  }

  return {
    jobs,
    currentJob,
    loading,
    currentPage,
    hasNextPage,
    totalCount,
    savedFilters,
    savedPage,
    recommendedJobs,
    aiRecommendedJobs,
    aiPowered,
    bookmarks,
    fetchJobs,
    fetchMoreJobs,
    fetchJob,
    fetchRecommendedJobs,
    fetchAIRecommendedJobs,
    fetchBookmarks,
    toggleBookmark,
    saveFilters,
    savePage
  }
})
