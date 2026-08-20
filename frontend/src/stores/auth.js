import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import authAPI from '@/api/auth'
import router from '@/router'

export const useAuthStore = defineStore('auth', () => {
  // State
  const token = ref(localStorage.getItem('token') || null)
  const user = ref(null)

  // Getters
  const isAuthenticated = computed(() => !!token.value)

  // Actions
  const signup = async (userData) => {
    try {
      const response = await authAPI.signup(userData)
      token.value = response.data.token
      user.value = response.data.user
      localStorage.setItem('token', response.data.token)
      router.push('/')
    } catch (error) {
      throw error
    }
  }

  const login = async (credentials) => {
    try {
      const response = await authAPI.login(credentials)
      token.value = response.data.token
      user.value = response.data.user
      localStorage.setItem('token', response.data.token)

      // 온보딩 동기화: localStorage에는 완료 기록이 있는데 DB에는 없으면 업데이트
      await syncOnboarding()

      router.push('/')
    } catch (error) {
      throw error
    }
  }

  const logout = async () => {
    try {
      await authAPI.logout()
    } catch (error) {
      // Handle logout error silently
    } finally {
      token.value = null
      user.value = null
      localStorage.removeItem('token')
      router.push('/login')
    }
  }

  const fetchProfile = async () => {
    try {
      const response = await authAPI.getProfile()
      user.value = response.data
    } catch (error) {
      // Handle fetch profile error silently
    }
  }

  const completeOnboarding = async () => {
    try {
      await authAPI.completeOnboarding()
      if (user.value) {
        user.value.onboarding_completed = true
      }
    } catch (error) {
      // Handle complete onboarding error silently
    }
  }

  const syncOnboarding = async () => {
    try {
      const localOnboardingCompleted = localStorage.getItem('onboarding_completed') === 'true'
      const dbOnboardingCompleted = user.value?.onboarding_completed || false

      // localStorage에는 완료 기록이 있는데 DB에는 없으면 동기화
      if (localOnboardingCompleted && !dbOnboardingCompleted) {
        await completeOnboarding()
      }
    } catch (error) {
      // Handle sync onboarding error silently
    }
  }

  const deleteAccount = async (password = null) => {
    try {
      await authAPI.deleteAccount(password)
      // 계정 삭제 후 로그아웃 처리
      token.value = null
      user.value = null
      localStorage.removeItem('token')
      router.push('/login')
    } catch (error) {
      throw error
    }
  }

  const updateEmploymentStatus = async () => {
    try {
      await authAPI.updateEmployment()
      // 프로필 다시 가져오기 (is_employed 업데이트)
      await fetchProfile()
    } catch (error) {
      throw error
    }
  }

  return {
    token,
    user,
    isAuthenticated,
    signup,
    login,
    logout,
    fetchProfile,
    completeOnboarding,
    syncOnboarding,
    deleteAccount,
    updateEmploymentStatus
  }
})