<template>
  <div class="hammer-status">
    <h4 class="text-center mb-3">🔨 나의 망치</h4>

    <!-- 로딩 또는 데이터 없음 상태 -->
    <div v-if="!user || !isUserDataValid" class="text-center text-white py-4">
      <div class="spinner-border spinner-border-sm mb-2" role="status">
        <span class="visually-hidden">로딩 중...</span>
      </div>
      <p class="mb-0">망치 정보를 불러오는 중...</p>
    </div>

    <!-- 정상 상태 -->
    <div v-else>
      <div class="hammer-display text-center">
        <div class="hammer-icon">{{ hammerInfo.icon }}</div>
        <div class="hammer-level">Lv.{{ level }}</div>
        <div class="hammer-title">{{ hammerInfo.name }}</div>
        <p class="hammer-description">{{ hammerInfo.description }}</p>
      </div>

      <div class="experience-section">
        <div class="experience-header">
          <span class="experience-label">경험치</span>
          <span class="experience-value">{{ currentExp }} / {{ nextLevelExp }} EXP</span>
        </div>

        <div class="progress-container">
          <div class="progress" style="height: 28px;">
            <div
              class="progress-bar"
              :style="`width: ${experiencePercent}%`"
              role="progressbar"
              :aria-valuenow="experiencePercent"
              aria-valuemin="0"
              aria-valuemax="100"
            >
              {{ experiencePercent }}%
            </div>
          </div>
        </div>

        <div class="next-level-info">
          <small class="text-muted">
            다음 레벨까지 <strong>{{ expToNextLevel }} EXP</strong> 필요
          </small>
        </div>
      </div>

      <!-- 경험치 획득 방법 -->
      <div class="exp-guide mt-3">
        <button
          class="btn btn-sm btn-outline-secondary w-100"
          @click="showGuide = !showGuide"
        >
          {{ showGuide ? '▲' : '▼' }} 경험치 획득 방법
        </button>

        <transition name="slide">
          <div v-if="showGuide" class="guide-content">
            <ul class="exp-actions">
              <li>📝 게시글 작성: <strong>+10 EXP</strong></li>
              <li>💬 댓글 작성: <strong>+5 EXP</strong></li>
              <li>⭐ 후기 작성: <strong>+15 EXP</strong></li>
              <li>📌 정책 북마크: <strong>+3 EXP</strong></li>
              <li>👍 도움이 됨 받기: <strong>+2 EXP</strong></li>
              <li>🎉 취업 성공 등록: <strong>+100 EXP</strong></li>
            </ul>
          </div>
        </transition>
      </div>

      <!-- 레벨업 시 축하 메시지 -->
      <transition name="fade">
        <div v-if="showLevelUp" class="level-up-message">
          🎉 레벨업! {{ hammerInfo.name }} 획득!
        </div>
      </transition>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'

const props = defineProps({
  user: {
    type: Object,
    default: () => null
  }
})

const showGuide = ref(false)
const showLevelUp = ref(false)

// 사용자 데이터 유효성 검사
const isUserDataValid = computed(() => {
  return props.user && typeof props.user === 'object'
})

const level = computed(() => {
  if (!isUserDataValid.value) return 1
  return props.user?.hammer_level || 1
})

const currentExp = computed(() => {
  if (!isUserDataValid.value) return 0
  return props.user?.experience || 0
})

// 레벨별 필요 경험치 계산 (레벨 * 1000)
const nextLevelExp = computed(() => level.value * 1000)

const expToNextLevel = computed(() => {
  return Math.max(0, nextLevelExp.value - currentExp.value)
})

const experiencePercent = computed(() => {
  const percent = Math.floor((currentExp.value / nextLevelExp.value) * 100)
  return Math.min(percent, 100)
})

// 레벨별 망치 정보
const hammerLevels = [
  { level: 1, name: '나무 망치', icon: '🔨', description: '첫 걸음을 뗀 작은 망치' },
  { level: 2, name: '돌 망치', icon: '🔨', description: '조금 단단해진 망치' },
  { level: 3, name: '철 망치', icon: '🔨⚡', description: '제법 묵직한 망치' },
  { level: 4, name: '단단한 망치', icon: '🔨⚡', description: '벽을 깨기 시작한 망치' },
  { level: 5, name: '강철 망치', icon: '🔨💎', description: '강한 의지의 망치' },
  { level: 6, name: '다이아몬드 망치', icon: '🔨💎✨', description: '빛나는 망치' },
  { level: 7, name: '마스터 망치', icon: '🔨⚡💎', description: '벽을 부수는 망치' },
  { level: 8, name: '전설의 망치', icon: '🔨⚡💎✨', description: '전설이 된 망치' },
  { level: 9, name: '신화의 망치', icon: '⚡🔨💎✨🌟', description: '신화 속의 망치' },
  { level: 10, name: '벽파괴왕', icon: '👑🔨⚡💎✨🌟', description: '모든 벽을 깨부순 최강의 망치!' }
]

const hammerInfo = computed(() => {
  const info = hammerLevels.find(h => h.level === level.value)
  return info || hammerLevels[0]
})

// 레벨업 감지
watch(() => props.user?.hammer_level, (newLevel, oldLevel) => {
  if (oldLevel && newLevel > oldLevel) {
    showLevelUp.value = true
    setTimeout(() => {
      showLevelUp.value = false
    }, 3000)
  }
})
</script>

<style scoped>
.hammer-status {
  background:
    linear-gradient(to right, #e74c3c 0px, #e74c3c 3px, transparent 3px, transparent 60px),
    repeating-linear-gradient(
      transparent,
      transparent 29px,
      #a8d5e2 29px,
      #a8d5e2 30px
    ),
    #fef9e7;
  padding: 25px;
  border-radius: 12px;
  color: #333;
  border: 2.5px solid #333;
  /* box-shadow: 5px 5px 0px #333; */
}

.hammer-display {
  margin-bottom: 20px;
}

.hammer-icon {
  font-size: 4rem;
  animation: float 3s ease-in-out infinite;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
}

@keyframes float {
  0%, 100% {
    transform: translateY(0px);
  }
  50% {
    transform: translateY(-10px);
  }
}

.hammer-level {
  font-size: 1.8rem;
  font-weight: bold;
  margin: 10px 0;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
}

.hammer-title {
  font-size: 1.3rem;
  font-weight: bold;
  margin-bottom: 5px;
}

.hammer-description {
  font-size: 0.9rem;
  opacity: 0.9;
  margin: 0;
}

.experience-section {
  background: rgba(255, 255, 255, 0.5);
  padding: 15px;
  border-radius: 8px;
  border: 2.5px solid #333;
  box-shadow: 3px 3px 0px #333;
}

.experience-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 10px;
  font-weight: 600;
}

.experience-label {
  font-size: 0.95rem;
}

.experience-value {
  font-size: 1rem;
  font-weight: bold;
}

.progress-container {
  margin-bottom: 8px;
}

.progress {
  background: rgba(255, 255, 255, 0.2);
  border-radius: 14px;
  overflow: hidden;
}

.progress-bar {
  background: linear-gradient(90deg, #4ECDC4 0%, #95E1D3 100%);
  font-weight: bold;
  color: #333;
  transition: width 0.8s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 8px rgba(78, 205, 196, 0.5);
}

.next-level-info {
  text-align: center;
}

.next-level-info .text-muted {
  color: #666 !important;
}

.exp-guide {
  margin-top: 15px;
}

.exp-guide .btn {
  background: rgba(255, 255, 255, 0.5);
  border: 2.5px solid #333 !important;
  color: #333;
  box-shadow: 3px 3px 0px #333 !important;
}

.exp-guide .btn:hover {
  background: rgba(255, 255, 255, 0.7);
  transform: translate(-2px, -2px);
  box-shadow: 5px 5px 0px #333 !important;
}

.guide-content {
  background: rgba(255, 255, 255, 0.5);
  padding: 15px;
  border-radius: 8px;
  margin-top: 10px;
  border: 2.5px solid #333;
  box-shadow: 3px 3px 0px #333;
}

.exp-actions {
  list-style: none;
  padding: 0;
  margin: 0;
}

.exp-actions li {
  padding: 8px 0;
  border-bottom: 1px solid rgba(0, 0, 0, 0.1);
  font-size: 0.9rem;
  color: #333;
}

.exp-actions li:last-child {
  border-bottom: none;
}

.exp-actions strong {
  color: #FF6B6B;
  font-weight: 700;
}

.level-up-message {
  position: fixed;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 30px 50px;
  border-radius: 20px;
  font-size: 1.8rem;
  font-weight: bold;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
  z-index: 9999;
  animation: levelUpBounce 0.6s ease;
}

@keyframes levelUpBounce {
  0% {
    transform: translate(-50%, -50%) scale(0.3);
    opacity: 0;
  }
  50% {
    transform: translate(-50%, -50%) scale(1.1);
  }
  100% {
    transform: translate(-50%, -50%) scale(1);
    opacity: 1;
  }
}

/* 트랜지션 */
.slide-enter-active,
.slide-leave-active {
  transition: all 0.3s ease;
}

.slide-enter-from {
  opacity: 0;
  transform: translateY(-10px);
}

.slide-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}

.fade-enter-active {
  animation: levelUpBounce 0.6s ease;
}

.fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-leave-to {
  opacity: 0;
}
</style>
