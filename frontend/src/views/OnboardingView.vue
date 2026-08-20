<!-- views/OnboardingView.vue -->
<template>
  <div class="onboarding">
    <div class="container text-center py-5">
      <div v-if="step === 1" class="step">
        <h1 class="display-3 mb-4">🧱</h1>
        <h2 class="mb-3">높은 벽 앞에 서 있습니다</h2>
        <p class="lead text-muted">취업이라는 벽은 높고 두껍습니다</p>
      </div>

      <div v-if="step === 2" class="step">
        <h1 class="display-3 mb-4">🔨</h1>
        <h2 class="mb-3">망치를 들어 벽을 부술 시간입니다</h2>
        <p class="lead text-muted">함께라면 어떤 벽도 넘을 수 있습니다</p>
      </div>

      <div v-if="step === 3" class="step">
        <h1 class="display-3 mb-4">📋</h1>
        <h2 class="mb-3">담벼락에 정보를 붙이며</h2>
        <p class="lead text-muted">함께 나아갑시다</p>
      </div>

      <div class="mt-5">
        <button
          v-if="step < 3"
          @click="nextStep"
          class="btn btn-primary btn-lg"
        >
          다음
        </button>
        <button
          v-else
          @click="completeOnboarding"
          class="btn btn-primary btn-lg"
        >
          시작하기
        </button>
      </div>

      <div class="mt-3">
        <span 
          v-for="i in 3" 
          :key="i" 
          class="step-indicator mx-1"
          :class="{ active: i === step }"
        ></span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()
const step = ref(1)

const nextStep = () => {
  if (step.value < 3) {
    step.value++
  }
}

const completeOnboarding = async () => {
  // localStorage에 온보딩 완료 기록
  localStorage.setItem('onboarding_completed', 'true')

  // 로그인한 사용자라면 DB에도 기록
  if (authStore.isAuthenticated) {
    await authStore.completeOnboarding()
  }

  // 홈으로 이동
  router.push('/')
}
</script>

<style scoped>
.onboarding {
  min-height: 80vh;
  display: flex;
  align-items: center;
}

.step {
  animation: fadeIn 0.5s;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}

.step-indicator {
  display: inline-block;
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: #ddd;
}

.step-indicator.active {
  background: #667eea;
}
</style>