<template>
  <router-link
    :to="`/jobs/${job.id}`"
    class="job-card"
  >
    <!-- 압정 장식 -->
    <img src="@/assets/압정.png" class="pushpin" alt="압정">

    <div class="job-header my-3">
      <h3 class="job-title">{{ job.job_title }}</h3>
      <p class="company-name">{{ job.company_name }}</p>
    </div>

    <div class="job-details">
      <div class="detail-item">
        <span class="detail-label">💼 고용형태</span>
        <span class="detail-value">{{ job.employment_type }}</span>
      </div>
      <div class="detail-item">
        <span class="detail-label">💰 급여</span>
        <span class="detail-value">{{ salaryDisplay }}</span>
      </div>
      <div class="detail-item">
        <span class="detail-label">📍 지역</span>
        <span class="detail-value">{{ regionDisplay }}</span>
      </div>
      <div class="detail-item">
        <span class="detail-label">📅 채용기간</span>
        <span class="detail-value">{{ job.recruitment_period }}</span>
      </div>
    </div>

    <div class="job-footer">
      <div class="badges-container">
        <span v-if="isNew" class="job-badge new">NEW</span>
      </div>
      <button class="btn-view-detail">자세히 보기 →</button>
    </div>
  </router-link>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  job: {
    type: Object,
    required: true
  }
})

const salaryDisplay = computed(() => {
  return `${props.job.salary} (${props.job.salary_type})`
})

const regionDisplay = computed(() => {
  // 주소에서 첫 번째 부분만 추출 (시/도)
  const parts = props.job.address.split(' ')
  return parts.slice(0, 2).join(' ')
})

const isNew = computed(() => {
  if (!props.job.posted_date) return false
  const postedDate = new Date(props.job.posted_date)
  const now = new Date()
  const diffDays = (now - postedDate) / (1000 * 60 * 60 * 24)
  return diffDays <= 7
})
</script>

<style scoped>
.job-card {
  background: url('@/assets/메모지.png') center/contain no-repeat;
  background-size: 100% 100%;
  padding: 30px;
  transition: all 0.3s ease;
  cursor: pointer;
  position: relative;
  text-decoration: none;
  display: block;
}

.job-card:hover {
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

.job-badge {
  padding: 5px 12px;
  border-radius: 15px;
  font-size: 0.7rem;
  font-weight: bold;
  display: inline-block;
  background: rgba(255, 255, 255, 0.9);
  color: #333;
  border: 1px solid #ddd;
}

.job-badge.new {
  background: var(--tip);
  color: #333;
  border-color: var(--tip);
}

.job-header {
  margin-bottom: 20px;
}

.job-title {
  font-size: 1.25rem;
  font-weight: bold;
  margin: 0 0 8px;
  color: #333;
  line-height: 1.4;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.company-name {
  color: #666;
  font-size: 0.9rem;
  margin: 0;
  font-weight: 600;
}

.job-details {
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
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.job-footer {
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
  .job-details {
    grid-template-columns: 1fr;
  }

  .job-title {
    font-size: 1.1rem;
  }
}
</style>
