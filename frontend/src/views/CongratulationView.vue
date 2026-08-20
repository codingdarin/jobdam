<!-- views/CongratulationView.vue -->
<template>
  <div class="congratulation">
    <div class="container text-center">
      <div class="celebration-box">
        <h1 class="display-3 mb-4">🎊 축하합니다! 🎊</h1>
        
        <div class="wall-break-animation mb-4">
          <h2 class="display-1">⚒️💥💥💥</h2>
        </div>

        <h3 class="mb-3">취업의 벽을 넘었습니다!</h3>
        
        <div class="badge-section my-5">
          <div class="golden-hammer">
            <h1 class="display-1">🏆</h1>
            <h4>황금 망치 획득!</h4>
          </div>
        </div>

        <p class="lead text-muted mb-4">
          후배들을 위한 조언을 남겨주세요
        </p>

        <div class="action-buttons">
          <router-link to="/community/create" class="btn btn-primary btn-lg me-3">
            후기 작성하기
          </router-link>
          <router-link to="/mypage" class="btn btn-outline-secondary btn-lg">
            나중에 하기
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()

onMounted(async () => {
  try {
    await authStore.updateEmploymentStatus()
  } catch (error) {
    // Handle error silently
  }
})
</script>

<style scoped>
.congratulation {
  min-height: 80vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 3rem 0;
}

.celebration-box {
  animation: fadeInUp 0.8s;
}

.wall-break-animation {
  animation: shake 0.5s;
}

.golden-hammer {
  background: linear-gradient(135deg, #ffd700 0%, #ffed4e 100%);
  border-radius: 1rem;
  padding: 2rem;
  display: inline-block;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.3);
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes shake {
  0%, 100% { transform: translateX(0); }
  25% { transform: translateX(-10px); }
  75% { transform: translateX(10px); }
}
</style>