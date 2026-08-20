<!-- views/SocialCallbackView.vue -->
<template>
  <div class="social-callback">
    <div class="container">
      <div class="text-center py-5">
        <LoadingSpinner v-if="loading" />
        <div v-else-if="error" class="alert alert-danger">
          <h4>로그인 실패</h4>
          <p>{{ error }}</p>
          <router-link to="/login" class="btn btn-primary mt-3">
            로그인 페이지로 돌아가기
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'
import axios from 'axios'

const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()

const loading = ref(true)
const error = ref(null)

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

onMounted(async () => {
  try {
    // URL 파라미터에서 토큰과 사용자명 추출 (백엔드 커스텀 어댑터에서 전달됨)
    const token = route.query.token
    const username = route.query.username

    if (!token) {
      throw new Error('토큰을 받지 못했습니다.')
    }

    // 토큰 저장
    authStore.token = token
    localStorage.setItem('token', token)

    // 사용자 정보 가져오기
    await authStore.fetchProfile()

    // 홈으로 리디렉션
    router.push('/')
  } catch (err) {
    error.value = err.response?.data?.detail || err.message || '소셜 로그인 중 오류가 발생했습니다.'
    loading.value = false
  }
})
</script>

<style scoped>
.social-callback {
  min-height: 60vh;
  display: flex;
  align-items: center;
  justify-content: center;
}
</style>
