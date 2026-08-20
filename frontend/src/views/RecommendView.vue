<!-- views/RecommendView.vue -->
<template>
  <div class="recommend">
    <div class="container">
      <div class="page-header mb-4">
        <h2>🎯 나를 위한 추천</h2>
        <p class="text-muted">프로필 기반으로 맞춤 정책을 추천해드립니다</p>
      </div>

      <!-- 추천 방식 선택 탭 -->
      <div class="recommendation-tabs mb-4">
        <button
          @click="activeTab = 'rule'"
          :class="['tab-button', { active: activeTab === 'rule' }]"
        >
          📋 규칙 기반 추천
        </button>
        <button
          @click="switchToAI"
          :class="['tab-button', { active: activeTab === 'ai' }]"
        >
          🤖 AI 추천
          <span v-if="aiPowered && activeTab === 'ai'" class="ai-badge">GPT</span>
        </button>
      </div>

      <!-- AI 추천 로딩 화면 -->
      <div v-if="loading && activeTab === 'ai'" class="ai-loading-container">
        <div class="ai-loading-content">
          <div class="hammer-animation mb-4">
            <span class="hammer">🔨</span>
            <span class="wall">🧱</span>
          </div>
          <h4 class="loading-message mb-3">{{ currentLoadingMessage }}</h4>
          <div class="progress mb-4" style="height: 8px;">
            <div
              class="progress-bar progress-bar-striped progress-bar-animated bg-success"
              :style="{ width: loadingProgress + '%' }"
            ></div>
          </div>

          <!-- 취업 팁 카드 -->
          <div class="job-tip-card">
            <div class="tip-icon">💡</div>
            <h5 class="tip-title">취업 꿀팁</h5>
            <p class="tip-content">{{ currentTip }}</p>
          </div>
        </div>
      </div>

      <!-- 일반 로딩 -->
      <LoadingSpinner v-else-if="loading" />

      <div v-else>
        <!-- 추천 정책 -->
        <section v-if="displayedPolicies.length > 0" class="mb-5">
          <div class="d-flex align-items-center justify-content-between mb-3">
            <h4 class="mb-0">✨ 맞춤 정책</h4>
            <span v-if="activeTab === 'ai' && aiPowered" class="badge bg-success">
              AI 분석 완료
            </span>
            <span v-else-if="activeTab === 'ai' && !aiPowered" class="badge bg-warning">
              규칙 기반 폴백
            </span>
          </div>
          <div class="row">
            <div v-for="policy in displayedPolicies" :key="policy.id" class="col-md-6 col-lg-4 mb-4">
              <PolicyCard :policy="policy" />
              <div v-if="policy.reason" class="reason-tag mt-2">
                <small class="text-success">
                  <strong>추천 이유:</strong> {{ policy.reason }}
                </small>
              </div>
            </div>
          </div>
        </section>

        <!-- 추천 정책이 없을 때 -->
        <div v-else class="empty-state">
          <div class="text-center py-5">
            <h3 class="mb-3">🤔 추천할 정책이 없습니다</h3>
            <p class="text-muted mb-4">
              프로필을 업데이트하거나 다른 정책을 둘러보세요
            </p>
            <div class="d-flex gap-3 justify-content-center">
              <router-link to="/mypage" class="btn btn-primary">
                프로필 수정
              </router-link>
              <router-link to="/policies" class="btn btn-outline-secondary">
                전체 정책 보기
              </router-link>
            </div>
          </div>
        </div>

        <!-- 추천 일자리 -->
        <section v-if="displayedJobs.length > 0" class="mb-5">
          <div class="d-flex align-items-center justify-content-between mb-3">
            <h4 class="mb-0">💼 맞춤 일자리</h4>
            <span v-if="activeTab === 'ai' && jobAiPowered" class="badge bg-success">
              AI 분석 완료
            </span>
            <span v-else-if="activeTab === 'ai' && !jobAiPowered" class="badge bg-warning">
              규칙 기반 폴백
            </span>
          </div>
          <div class="row">
            <div v-for="job in displayedJobs" :key="job.id" class="col-md-6 col-lg-4 mb-4">
              <JobCard :job="job" />
              <div v-if="job.reason" class="reason-tag mt-2">
                <small class="text-success">
                  <strong>추천 이유:</strong> {{ job.reason }}
                </small>
              </div>
            </div>
          </div>
        </section>

        <!-- 인기 정책 -->
        <section v-if="popularPolicies.length > 0" class="mt-5">
          <h4 class="mb-3">💡 이런 정책도 있어요</h4>
          <div class="row">
            <div v-for="policy in popularPolicies" :key="policy.id" class="col-md-4 mb-3">
              <div class="card h-100 popular-card">
                <div class="card-body">
                  <h6 class="card-title">{{ policy.title }}</h6>
                  <p class="card-text text-muted small">{{ policy.organization }}</p>
                  <router-link :to="`/policies/${policy.id}`" class="btn btn-sm btn-outline-secondary">
                    자세히 보기 →
                  </router-link>
                </div>
              </div>
            </div>
          </div>
        </section>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, ref, watch, onUnmounted } from 'vue'
import { usePolicyStore } from '@/stores/policy'
import { useJobStore } from '@/stores/job'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'
import PolicyCard from '@/components/policy/PolicyCard.vue'
import JobCard from '@/components/job/JobCard.vue'

const policyStore = usePolicyStore()
const jobStore = useJobStore()
const activeTab = ref('rule') // 'rule' 또는 'ai'

const loading = computed(() => policyStore.loading || jobStore.loading)
const recommendedPolicies = computed(() => policyStore.recommendedPolicies)
const aiRecommendedPolicies = computed(() => policyStore.aiRecommendedPolicies)
const aiPowered = computed(() => policyStore.aiPowered)

// 일자리 추천
const recommendedJobs = computed(() => jobStore.recommendedJobs)
const aiRecommendedJobs = computed(() => jobStore.aiRecommendedJobs)
const jobAiPowered = computed(() => jobStore.aiPowered)

// AI 로딩 애니메이션
const loadingMessages = [
  '🔨 취업의 벽에 개구멍 뚫는 중...',
  '🔥 취업 열정 불태우는 중...',
  '🎯 AI가 당신의 프로필 분석 중...',
  '✨ 맞춤형 정책 찾는 중...',
  '🚀 취업 로켓 발사 준비 중...',
  '💪 망치 레벨업 중...',
  '🎁 숨겨진 정책 발굴 중...'
]

const jobTips = [
  '정책 후기를 작성하면 다른 청년들에게 큰 도움이 됩니다!',
  '관심 분야를 구체적으로 작성하면 더 정확한 추천을 받을 수 있어요.',
  '여러 정책을 동시에 지원 가능합니다. 망설이지 마세요!',
  '북마크 기능으로 관심 정책을 저장해두면 놓치지 않아요.',
  '지역별 정책도 확인해보세요. 생각보다 많은 기회가 있습니다!',
  '매주 새로운 정책이 업데이트됩니다. 자주 방문하세요!',
  '프로필을 자세히 작성할수록 AI 추천이 정확해집니다.'
]

const currentLoadingMessage = ref(loadingMessages[0])
const currentTip = ref(jobTips[0])
const loadingProgress = ref(0)
let messageInterval = null
let tipInterval = null
let progressInterval = null

// 로딩 애니메이션 시작
const startLoadingAnimation = () => {
  let messageIndex = 0
  let tipIndex = 0
  loadingProgress.value = 0

  // 메시지 순환 (3초마다)
  messageInterval = setInterval(() => {
    messageIndex = (messageIndex + 1) % loadingMessages.length
    currentLoadingMessage.value = loadingMessages[messageIndex]
  }, 3000)

  // 팁 순환 (5초마다)
  tipInterval = setInterval(() => {
    tipIndex = (tipIndex + 1) % jobTips.length
    currentTip.value = jobTips[tipIndex]
  }, 5000)

  // 진행률 애니메이션 (0.5초마다 증가)
  progressInterval = setInterval(() => {
    if (loadingProgress.value < 90) {
      loadingProgress.value += Math.random() * 15
      if (loadingProgress.value > 90) loadingProgress.value = 90
    }
  }, 500)
}

// 로딩 애니메이션 정리
const stopLoadingAnimation = () => {
  if (messageInterval) {
    clearInterval(messageInterval)
    messageInterval = null
  }
  if (tipInterval) {
    clearInterval(tipInterval)
    tipInterval = null
  }
  if (progressInterval) {
    clearInterval(progressInterval)
    progressInterval = null
  }
  loadingProgress.value = 100
}

// 로딩 상태 감지
watch(() => loading.value && activeTab.value === 'ai', (isLoading) => {
  if (isLoading) {
    startLoadingAnimation()
  } else {
    stopLoadingAnimation()
  }
})

onUnmounted(() => {
  stopLoadingAnimation()
})

// 현재 탭에 따라 표시할 정책
const displayedPolicies = computed(() => {
  return activeTab.value === 'ai' ? aiRecommendedPolicies.value : recommendedPolicies.value
})

// 현재 탭에 따라 표시할 일자리
const displayedJobs = computed(() => {
  return activeTab.value === 'ai' ? aiRecommendedJobs.value : recommendedJobs.value
})

// 인기 정책 (조회수 높은 순)
const popularPolicies = computed(() => {
  return policyStore.policies.slice(0, 6)
})

// AI 탭 전환 시 데이터 로드
const switchToAI = async () => {
  activeTab.value = 'ai'
  if (aiRecommendedPolicies.value.length === 0) {
    await policyStore.fetchAIRecommendedPolicies()
  }
  if (aiRecommendedJobs.value.length === 0) {
    await jobStore.fetchAIRecommendedJobs()
  }
}

onMounted(async () => {
  // 규칙 기반 추천 가져오기
  await Promise.all([
    policyStore.fetchRecommendedPolicies(),
    jobStore.fetchRecommendedJobs()
  ])

  // 인기 정책 가져오기 (조회수 순)
  await policyStore.fetchPolicies({ ordering: '-view_count' })
})
</script>

<style scoped>
.recommend {
  padding: 2rem 0;
}

.page-header {
  text-align: center;
  margin-bottom: 3rem;
}

.page-header h2 {
  margin-bottom: 0.5rem;
}

.reason-tag {
  background: #f0fff4;
  padding: 8px 12px;
  border-radius: 6px;
  border-left: 3px solid var(--success);
}

.empty-state {
  min-height: 400px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.popular-card {
  transition: all 0.3s ease;
  border: 2px solid #f0f0f0;
}

.popular-card:hover {
  border-color: var(--secondary);
  transform: translateY(-5px);
  box-shadow: 0 4px 12px rgba(0,0,0,0.1);
}

.d-flex.gap-3 {
  gap: 1rem;
}

.recommendation-tabs {
  display: flex;
  justify-content: center;
  gap: 1rem;
  margin-bottom: 2rem;
}

.tab-button {
  padding: 12px 24px;
  border: 2px solid #e0e0e0;
  background: white;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 8px;
}

.tab-button:hover {
  border-color: var(--secondary);
  transform: translateY(-2px);
}

.tab-button.active {
  background: var(--secondary);
  color: white;
  border-color: var(--secondary);
  box-shadow: 0 4px 12px rgba(78, 205, 196, 0.3);
}

.ai-badge {
  background: rgba(255, 255, 255, 0.3);
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 0.75rem;
  font-weight: bold;
}

.badge {
  padding: 6px 12px;
  border-radius: 12px;
  font-size: 0.85rem;
}

/* AI 로딩 화면 */
.ai-loading-container {
  min-height: 500px;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 3rem 1rem;
}

.ai-loading-content {
  max-width: 600px;
  width: 100%;
  text-align: center;
  background: white;
  padding: 3rem 2rem;
  border-radius: 20px;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.1);
}

.hammer-animation {
  font-size: 4rem;
  animation: hammer-swing 1.5s ease-in-out infinite;
}

@keyframes hammer-swing {
  0%, 100% {
    transform: rotate(-10deg);
  }
  50% {
    transform: rotate(10deg);
  }
}

.hammer {
  display: inline-block;
  animation: hammer-hit 1.5s ease-in-out infinite;
}

@keyframes hammer-hit {
  0%, 100% {
    transform: translateX(-10px);
  }
  50% {
    transform: translateX(10px);
  }
}

.wall {
  display: inline-block;
  margin-left: 10px;
  animation: wall-shake 1.5s ease-in-out infinite;
}

@keyframes wall-shake {
  0%, 100% {
    transform: translateX(0);
  }
  50% {
    transform: translateX(-5px);
  }
}

.loading-message {
  color: #2c3e50;
  font-weight: 600;
  font-size: 1.3rem;
  animation: fade-in-out 3s ease-in-out infinite;
}

@keyframes fade-in-out {
  0%, 100% {
    opacity: 0.7;
  }
  50% {
    opacity: 1;
  }
}

.job-tip-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 2rem;
  border-radius: 15px;
  box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
  animation: slide-up 0.5s ease-out;
}

@keyframes slide-up {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.tip-icon {
  font-size: 3rem;
  margin-bottom: 1rem;
  animation: pulse 2s ease-in-out infinite;
}

@keyframes pulse {
  0%, 100% {
    transform: scale(1);
  }
  50% {
    transform: scale(1.1);
  }
}

.tip-title {
  font-weight: 700;
  margin-bottom: 1rem;
  font-size: 1.2rem;
}

.tip-content {
  font-size: 1rem;
  line-height: 1.6;
  margin: 0;
  opacity: 0.95;
}
</style>
