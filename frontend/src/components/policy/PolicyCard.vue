<template>
  <router-link
    :to="`/policies/${policy.id}`"
    class="policy-card"
  >
    <!-- 압정 장식 -->
    <img src="@/assets/압정.png" class="pushpin" alt="압정">

    <div class="policy-header">
      <h3 class="policy-title">{{ policy.title }}</h3>
      <p class="policy-organization">{{ policy.organization }}</p>
    </div>

    <div class="policy-details">
      <div class="detail-item">
        <span class="detail-label">📍 지역</span>
        <span class="detail-value">{{ regionDisplay }}</span>
      </div>
      <div class="detail-item">
        <span class="detail-label">👥 연령</span>
        <span class="detail-value">{{ ageRange }}</span>
      </div>
      <div class="detail-item">
        <span class="detail-label">📚 학력</span>
        <span class="detail-value">{{ policy.education || '무관' }}</span>
      </div>
      <div class="detail-item">
        <span class="detail-label">⏰ 마감</span>
        <span class="detail-value" :class="{ 'text-danger': isDeadlineSoon }">
          {{ deadlineDisplay }}
        </span>
      </div>
    </div>

    <div class="policy-footer">
      <!-- 배지: 마감임박 및 NEW (둘 다 적용 가능) -->
      <div class="badges-container">
        <span v-if="isNew" class="policy-badge new">NEW</span>
        <span v-if="isDeadlineSoon" class="policy-badge urgent">마감임박</span>
      </div>
      <button class="btn-view-detail">자세히 보기 →</button>
    </div>
  </router-link>
</template>

<script setup>
import { computed } from 'vue'
import { formatDate, formatAgeRange, formatRegion, formatDeadline } from '@/utils/formatters'

const props = defineProps({
  policy: {
    type: Object,
    required: true
  }
})

const regionDisplay = computed(() => formatRegion(props.policy.region))
const ageRange = computed(() => formatAgeRange(props.policy.age_min, props.policy.age_max))
const deadlineDisplay = computed(() => formatDeadline(props.policy.application_end))

const isNew = computed(() => {
  if (!props.policy.application_start) return false
  const startDate = new Date(props.policy.application_start)
  const now = new Date()
  const diffDays = (now - startDate) / (1000 * 60 * 60 * 24)
  // 미래 시작일 또는 시작일로부터 3일 이내
  return diffDays <= 3
})

const isDeadlineSoon = computed(() => {
  if (!props.policy.application_end) return false
  const deadline = new Date(props.policy.application_end)
  const now = new Date()
  const diffDays = (deadline - now) / (1000 * 60 * 60 * 24)
  return diffDays >= 0 && diffDays <= 7
})

</script>

<style scoped>
.policy-card {
  background: url('@/assets/메모지.png') center/contain no-repeat;
  background-size: 100% 100%;
  padding: 30px;
  transition: all 0.3s ease;
  cursor: pointer;
  position: relative;
  text-decoration: none;
  display: block;
}

.policy-card:hover {
  transform: translateY(-8px);
  z-index: 10;
}

/* 압정 장식 */
.pushpin {
  position: absolute;
  top: 8px;
  left: 50%;
  transform: translateX(-50%);
  width: 28px;
  height: 28px;
  z-index: 1;
  pointer-events: none;
}

.badges-container {
  display: flex;
  gap: 8px;
  align-items: center;
}

.policy-badge {
  padding: 5px 12px;
  border-radius: 15px;
  font-size: 0.7rem;
  font-weight: bold;
  display: inline-block;
  background: rgba(255, 255, 255, 0.9);
  color: #333;
  border: 1px solid #ddd;
}

.policy-badge.urgent {
  background: var(--primary);
  color: white;
  border-color: var(--primary);
}

.policy-badge.new {
  background: var(--tip);
  color: #333;
  border-color: var(--tip);
}

.policy-header {
  margin-bottom: 20px;
}

.policy-title {
  font-size: 1.25rem;
  font-weight: bold;
  margin: 15px 0 8px;
  color: #333;
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.policy-organization {
  color: #666;
  font-size: 0.9rem;
  margin: 0;
}

.policy-details {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  margin-bottom: 20px;
}

.detail-item {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.detail-label {
  font-size: 0.8rem;
  color: #888;
  font-weight: 500;
}

.detail-value {
  font-size: 0.9rem;
  color: #333;
  font-weight: 600;
}

.policy-footer {
  border-top: 1px dashed #ddd;
  padding-top: 15px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
}

.btn-view-detail {
  background:
    linear-gradient(to right, #e74c3c 0px, #e74c3c 3px, transparent 3px, transparent 35px),
    #fef9e7;
  border: 2.5px solid #333;
  color: #333;
  padding: 10px 24px;
  border-radius: 8px;
  font-size: 0.9rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  flex-shrink: 0;
  box-shadow: 3px 3px 0px #333;
}

.btn-view-detail:hover {
  background:
    linear-gradient(to right, #e74c3c 0px, #e74c3c 3px, transparent 3px, transparent 35px),
    #fff9db;
  transform: translate(-2px, -2px);
  box-shadow: 5px 5px 0px #333;
}

@media (max-width: 576px) {
  .policy-details {
    grid-template-columns: 1fr;
  }

  .policy-title {
    font-size: 1.1rem;
  }
}
</style>
