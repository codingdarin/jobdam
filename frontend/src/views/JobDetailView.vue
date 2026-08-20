<!-- views/JobDetailView.vue -->
<template>
  <div class="job-detail">
    <div class="container">
      <LoadingSpinner v-if="loading" />

      <div v-else-if="job" class="job-content">
        <!-- 상단 버튼 -->
        <div class="mb-3 d-flex gap-2">
          <button @click="$router.back()" class="btn btn-outline-secondary">
            ← 목록으로
          </button>
          <button
            v-if="isAuthenticated"
            @click="handleBookmark"
            class="btn btn-outline-warning"
          >
            {{ isBookmarked ? '⭐ 북마크됨' : '☆ 북마크' }}
          </button>
        </div>

        <!-- 채용공고 카드 -->
        <div class="detail-card">
          <div class="card-header">
            <h1 class="job-title">{{ job.job_title }}</h1>
            <h2 class="company-name">{{ job.company_name }}</h2>
            <div class="meta-info">
              <span class="badge bg-primary">{{ job.employment_type }}</span>
              <span class="text-muted ms-2">조회수 {{ job.view_count }}</span>
            </div>
          </div>

          <div class="card-body">
            <!-- 기본 정보 -->
            <section class="info-section">
              <h3 class="section-title">📋 기본 정보</h3>
              <div class="info-grid">
                <div class="info-item">
                  <span class="info-label">고용형태</span>
                  <span class="info-value">{{ job.employment_type }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">신입/경력</span>
                  <span class="info-value">{{ job.entry_type }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">경력요구</span>
                  <span class="info-value">{{ job.required_career }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">학력요구</span>
                  <span class="info-value">{{ job.required_education }}</span>
                </div>
              </div>
            </section>

            <!-- 급여 정보 -->
            <section class="info-section">
              <h3 class="section-title">💰 급여 정보</h3>
              <div class="salary-box">
                <span class="salary-amount">{{ job.salary }}</span>
                <span class="salary-type">({{ job.salary_type }})</span>
              </div>
            </section>

            <!-- 근무지 -->
            <section class="info-section">
              <h3 class="section-title">📍 근무지</h3>
              <p class="address">{{ job.address }}</p>
            </section>

            <!-- 연락처 -->
            <section class="info-section">
              <h3 class="section-title">📞 연락처</h3>
              <p class="contact">{{ job.contact }}</p>
            </section>

            <!-- 채용 기간 -->
            <section class="info-section">
              <h3 class="section-title">📅 채용 기간</h3>
              <p class="period">{{ job.recruitment_period }}</p>
            </section>

            <!-- 등록 정보 -->
            <section class="info-section">
              <h3 class="section-title">🏢 등록 정보</h3>
              <div class="info-grid">
                <div class="info-item">
                  <span class="info-label">등록기관</span>
                  <span class="info-value">{{ job.registration_agency }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">공고등록일</span>
                  <span class="info-value">{{ formatDate(job.posted_date) }}</span>
                </div>
                <div class="info-item">
                  <span class="info-label">등록일</span>
                  <span class="info-value">{{ formatDate(job.registered_date) }}</span>
                </div>
              </div>
            </section>
          </div>
        </div>
      </div>

      <div v-else class="text-center py-5">
        <p class="text-muted">채용공고를 찾을 수 없습니다.</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useJobStore } from '@/stores/job'
import { useAuthStore } from '@/stores/auth'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'

const route = useRoute()
const jobStore = useJobStore()
const authStore = useAuthStore()

const job = ref(null)
const loading = ref(true)

const isAuthenticated = computed(() => authStore.isAuthenticated)
const isBookmarked = computed(() => {
  if (!job.value) return false
  return jobStore.bookmarks.some(b => b.job.id === job.value.id)
})

const formatDate = (dateString) => {
  if (!dateString) return '-'
  return new Date(dateString).toLocaleDateString('ko-KR')
}

const handleBookmark = async () => {
  if (!isAuthenticated.value) {
    alert('로그인이 필요합니다.')
    return
  }
  const jobId = parseInt(route.params.id)
  await jobStore.toggleBookmark(jobId)
}

onMounted(async () => {
  loading.value = true
  try {
    await Promise.all([
      jobStore.fetchJob(route.params.id),
      isAuthenticated.value ? jobStore.fetchBookmarks() : Promise.resolve()
    ])
    job.value = jobStore.currentJob
  } catch (error) {
    // Handle error silently
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.job-detail {
  padding: 2rem 0;
}

.job-content {
  max-width: 900px;
  margin: 0 auto;
}

.detail-card {
  background: white;
  border-radius: 12px;
  border: 2.5px solid #333;
  box-shadow: 5px 5px 0px #333;
  overflow: hidden;
  transition: all 0.3s ease;
}

.detail-card:hover {
  transform: translate(-2px, -2px);
  box-shadow: 7px 7px 0px #333;
}

.card-header {
  background:
    linear-gradient(to right, #e74c3c 0px, #e74c3c 3px, transparent 3px, transparent 60px),
    repeating-linear-gradient(
      transparent,
      transparent 29px,
      #a8d5e2 29px,
      #a8d5e2 30px
    ),
    #fef9e7;
  border-bottom: 2.5px solid #333;
  color: #333;
  padding: 2rem;
}

.job-title {
  font-size: 2rem;
  font-weight: bold;
  margin: 0 0 0.5rem;
}

.company-name {
  font-size: 1.5rem;
  font-weight: 600;
  margin: 0 0 1rem;
  opacity: 0.9;
}

.meta-info {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.card-body {
  padding: 2rem;
  border-left: 2.5px solid #333;
}

.info-section {
  margin-bottom: 2rem;
  padding-bottom: 2rem;
  border-bottom: 1px solid #e0e0e0;
}

.info-section:last-child {
  border-bottom: none;
  margin-bottom: 0;
  padding-bottom: 0;
}

.section-title {
  font-size: 1.25rem;
  font-weight: bold;
  color: #333;
  margin-bottom: 1rem;
}

.info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 1rem;
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.info-label {
  font-size: 0.875rem;
  color: #666;
  font-weight: 500;
}

.info-value {
  font-size: 1rem;
  color: #333;
  font-weight: 600;
}

.salary-box {
  background: #f8f9fa;
  padding: 1.5rem;
  border-radius: 8px;
  border: 2.5px solid #333;
  border-left: 6px solid var(--primary);
  box-shadow: 3px 3px 0px #333;
}

.salary-amount {
  font-size: 1.5rem;
  font-weight: bold;
  color: var(--primary);
  margin-right: 0.5rem;
}

.salary-type {
  font-size: 1rem;
  color: #666;
}

.address,
.contact,
.period {
  font-size: 1rem;
  color: #333;
  line-height: 1.6;
  margin: 0;
}

@media (max-width: 768px) {
  .job-title {
    font-size: 1.5rem;
  }

  .company-name {
    font-size: 1.25rem;
  }

  .info-grid {
    grid-template-columns: 1fr;
  }
}
</style>
