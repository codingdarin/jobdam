<!-- views/JobListView.vue -->
<template>
  <div class="job-list">
    <div class="container">
      <h2 class="mb-4">{{ pageTitle }}</h2>

      <!-- 필터 -->
      <div class="filter-section mb-4">
        <div class="row g-3">
          <div class="col-md-3">
            <label class="form-label">고용형태</label>
            <select v-model="filters.employment_type" class="form-select" @change="handleFilterChange">
              <option value="">전체</option>
              <option value="상용직">상용직</option>
              <option value="계약직">계약직</option>
            </select>
          </div>
          <div class="col-md-3">
            <label class="form-label">지역</label>
            <input
              v-model="filters.region"
              type="text"
              class="form-control"
              placeholder="예: 서울, 경기"
              @keyup.enter="handleFilterChange"
            />
          </div>
          <div class="col-md-3">
            <label class="form-label">정렬</label>
            <select v-model="filters.ordering" class="form-select" @change="handleFilterChange">
              <option value="-posted_date">최신순</option>
              <option value="posted_date">오래된 순</option>
              <option value="-view_count">조회순</option>
            </select>
          </div>
          <div class="col-md-3">
            <label class="form-label">검색</label>
            <input
              v-model="filters.keyword"
              type="text"
              class="form-control"
              placeholder="회사명, 직종명"
              @keyup.enter="handleSearch"
            />
          </div>
        </div>
      </div>

      <!-- 로딩 -->
      <LoadingSpinner v-if="loading && currentPage === 1" />

      <!-- Carousel 페이지네이션 -->
      <div v-else-if="paginatedJobs.length > 0" class="carousel-wrapper">
        <!-- 페이지 정보 -->
        <div class="page-info text-center mb-3">
          <span class="badge bg-primary">
            {{ currentPage }} / {{ totalPages }} 페이지
          </span>
          <span class="text-muted ms-2">
            (총 {{ totalCount }}개)
          </span>
        </div>

        <!-- Carousel -->
        <div id="jobCarousel" class="carousel slide" data-bs-ride="false">
          <div class="carousel-inner">
            <div
              v-for="(pageGroup, pageIndex) in paginatedJobs"
              :key="pageIndex"
              class="carousel-item"
              :class="{ active: pageIndex === currentPage - 1 }"
            >
              <div class="row g-4">
                <div
                  class="col-md-6 col-lg-4 mb-4 px-3"
                  v-for="job in pageGroup"
                  :key="job.id"
                >
                  <JobCard :job="job" />
                </div>
              </div>
            </div>
          </div>

          <!-- 좌우 화살표 -->
          <button
            class="carousel-control-prev"
            type="button"
            @click="prevPage"
            :disabled="currentPage === 1"
          >
            <span class="carousel-control-prev-icon" aria-hidden="true"></span>
            <span class="visually-hidden">이전</span>
          </button>
          <button
            class="carousel-control-next"
            type="button"
            @click="nextPage"
            :disabled="currentPage === totalPages && !jobStore.hasNextPage"
          >
            <span class="carousel-control-next-icon" aria-hidden="true"></span>
            <span class="visually-hidden">다음</span>
          </button>
        </div>

        <!-- 페이지 인디케이터 -->
        <div class="page-indicators mt-4">
          <nav aria-label="Page navigation">
            <ul class="pagination justify-content-center">
              <li class="page-item" :class="{ disabled: currentPage === 1 }">
                <a class="page-link" href="#" @click.prevent="goToPage(1)" title="첫 페이지">
                  &lt;&lt;
                </a>
              </li>
              <li class="page-item" :class="{ disabled: currentPage === 1 }">
                <a class="page-link" href="#" @click.prevent="prevPage" title="이전 페이지">
                  &lt;
                </a>
              </li>

              <li
                v-for="page in visiblePages"
                :key="page"
                class="page-item"
                :class="{ active: page === currentPage }"
              >
                <a class="page-link" href="#" @click.prevent="goToPage(page)">
                  {{ page }}
                </a>
              </li>

              <li class="page-item" :class="{ disabled: currentPage === totalPages }">
                <a class="page-link" href="#" @click.prevent="nextPage" title="다음 페이지">
                  &gt;
                </a>
              </li>
              <li class="page-item" :class="{ disabled: currentPage === totalPages }">
                <a class="page-link" href="#" @click.prevent="goToPage(totalPages)" title="마지막 페이지">
                  &gt;&gt;
                </a>
              </li>
            </ul>
          </nav>
        </div>

        <!-- 로딩 중 (페이지 전환 시) -->
        <div v-if="loading" class="text-center py-3">
          <div class="spinner-border spinner-border-sm text-primary" role="status">
            <span class="visually-hidden">Loading...</span>
          </div>
          <span class="text-muted ms-2">채용공고를 불러오는 중...</span>
        </div>
      </div>

      <!-- 채용공고 없음 -->
      <div v-else-if="!loading && jobs.length === 0" class="text-center text-muted py-5">
        <p class="mb-2">채용공고가 없습니다.</p>
        <small>필터 조건을 변경해보세요.</small>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'
import { useJobStore } from '@/stores/job'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'
import JobCard from '@/components/job/JobCard.vue'
import { useRoute, useRouter } from 'vue-router'

const jobStore = useJobStore()
const route = useRoute()
const router = useRouter()

// 한 페이지에 표시할 채용공고 개수
const ITEMS_PER_PAGE = 6

// 페이지 타입 및 제목
const pageType = computed(() => {
  if (route.name === 'SeniorJobList') return 'senior'
  if (route.name === 'PwdJobList') return 'pwd'
  return 'all'
})

const pageTitle = computed(() => {
  if (pageType.value === 'senior') return '👴 어르신 채용공고'
  if (pageType.value === 'pwd') return '♿ 장애인 채용공고'
  return '💼 전체 채용공고'
})

// 현재 페이지 (저장된 페이지가 있으면 복원)
const currentPage = ref(jobStore.savedPage || 1)

// 저장된 필터가 있으면 복원, 없으면 기본값
const filters = ref({
  ordering: jobStore.savedFilters.ordering || '-posted_date',
  employment_type: jobStore.savedFilters.employment_type || '',
  region: jobStore.savedFilters.region || '',
  keyword: jobStore.savedFilters.keyword || ''
})

const jobs = computed(() => jobStore.jobs)
const loading = computed(() => jobStore.loading)
const totalCount = computed(() => jobStore.totalCount || jobs.value.length)

// 채용공고를 페이지별로 그룹화
const paginatedJobs = computed(() => {
  const result = []
  for (let i = 0; i < jobs.value.length; i += ITEMS_PER_PAGE) {
    result.push(jobs.value.slice(i, i + ITEMS_PER_PAGE))
  }
  return result
})

// 총 페이지 수
const totalPages = computed(() => {
  if (totalCount.value > 0) {
    return Math.ceil(totalCount.value / ITEMS_PER_PAGE)
  }
  return paginatedJobs.value.length || 1
})

// 표시할 페이지 번호들 (최대 5개)
const visiblePages = computed(() => {
  const pages = []
  const maxVisible = 5
  let start = Math.max(1, currentPage.value - Math.floor(maxVisible / 2))
  let end = Math.min(totalPages.value, start + maxVisible - 1)

  if (end - start + 1 < maxVisible) {
    start = Math.max(1, end - maxVisible + 1)
  }

  for (let i = start; i <= end; i++) {
    pages.push(i)
  }
  return pages
})

// 백엔드 API로 필터링하기 위한 파라미터 변환
const buildQueryParams = () => {
  const params = {}

  // 페이지 타입에 따라 api_source 설정
  if (pageType.value === 'senior') {
    params.api_source = 'silver'
  } else if (pageType.value === 'pwd') {
    params.api_source = 'pwd'
  }
  // 'all'인 경우 api_source 파라미터를 추가하지 않음 (전체 채용공고)

  if (filters.value.ordering) {
    params.ordering = filters.value.ordering
  }

  if (filters.value.employment_type) {
    params.employment_type = filters.value.employment_type
  }

  if (filters.value.region) {
    params.region = filters.value.region
  }

  if (filters.value.keyword) {
    params.search = filters.value.keyword
  }

  return params
}

// 페이지 이동
const goToPage = async (page) => {
  if (page < 1 || page > totalPages.value) return

  // 필요한 경우 충분한 데이터가 있을 때까지 로드
  const neededItems = page * ITEMS_PER_PAGE
  while (jobs.value.length < neededItems && jobStore.hasNextPage && !loading.value) {
    await jobStore.fetchMoreJobs(buildQueryParams())
  }

  // 데이터 로드 후 페이지 이동
  currentPage.value = page
  jobStore.savePage(page)
}

// 이전 페이지
const prevPage = () => {
  if (currentPage.value > 1) {
    goToPage(currentPage.value - 1)
  }
}

// 다음 페이지
const nextPage = async () => {
  if (currentPage.value < totalPages.value) {
    await goToPage(currentPage.value + 1)
  }
}

// URL 쿼리와 동기화: 필터 변경 시 라우터 쿼리를 갱신
const handleFilterChange = async () => {
  currentPage.value = 1
  jobStore.savePage(1)
  jobStore.saveFilters(filters.value)

  const q = {}
  if (filters.value.ordering) q.ordering = filters.value.ordering
  if (filters.value.employment_type) q.employment_type = filters.value.employment_type
  if (filters.value.region) q.region = filters.value.region
  if (filters.value.keyword) q.search = filters.value.keyword

  await router.replace({ query: q })
}

const handleSearch = async () => {
  await handleFilterChange()
}

// 이전 필터 저장 (변경 감지용)
let previousFilters = { ...filters.value }

// 쿼리 변경을 관찰하여 필터 및 데이터 동기화
watch(() => route.query, async (q) => {
  const newFilters = {
    ordering: q.ordering || jobStore.savedFilters.ordering || '-posted_date',
    employment_type: q.employment_type || jobStore.savedFilters.employment_type || '',
    region: q.region || jobStore.savedFilters.region || '',
    keyword: q.search || jobStore.savedFilters.keyword || ''
  }

  // 필터가 실제로 변경되었는지 확인
  const filtersChanged =
    previousFilters.ordering !== newFilters.ordering ||
    previousFilters.employment_type !== newFilters.employment_type ||
    previousFilters.region !== newFilters.region ||
    previousFilters.keyword !== newFilters.keyword

  filters.value = newFilters
  previousFilters = { ...newFilters }

  // 상태 저장
  jobStore.saveFilters(filters.value)

  // 데이터 로드
  if (filtersChanged) {
    currentPage.value = 1
    jobStore.savePage(1)
  } else {
    currentPage.value = jobStore.savedPage || 1
  }

  await jobStore.fetchJobs(buildQueryParams())

  // 복원된 페이지로 이동하기 위해 필요한 데이터 로드
  if (currentPage.value > 1) {
    const neededItems = currentPage.value * ITEMS_PER_PAGE
    while (jobs.value.length < neededItems && jobStore.hasNextPage && !loading.value) {
      await jobStore.fetchMoreJobs(buildQueryParams())
    }
  }
}, { immediate: true })
</script>

<style scoped>
.job-list {
  padding: 2rem 0;
  position: relative;
}

.filter-section {
  background: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.carousel-wrapper {
  margin-top: 2rem;
}

.page-info {
  font-size: 1rem;
  margin-bottom: 1.5rem;
}

/* Carousel 스타일 */
.carousel {
  min-height: 600px;
}

.carousel-inner {
  padding: 20px 0;
}

.carousel-item {
  transition: transform 0.6s ease-in-out;
}

/* 화살표 스타일 개선 */
.carousel-control-prev,
.carousel-control-next {
  width: 50px;
  height: 50px;
  top: 50%;
  transform: translateY(-50%);
  background-color: rgba(0, 0, 0, 0.5);
  border-radius: 50%;
  opacity: 0.8;
}

.carousel-control-prev {
  left: -60px;
}

.carousel-control-next {
  right: -60px;
}

.carousel-control-prev:hover,
.carousel-control-next:hover {
  opacity: 1;
  background-color: rgba(0, 0, 0, 0.7);
}

.carousel-control-prev:disabled,
.carousel-control-next:disabled {
  opacity: 0.3;
  cursor: not-allowed;
}

.carousel-control-prev-icon,
.carousel-control-next-icon {
  width: 30px;
  height: 30px;
}

/* 페이지네이션 스타일 */
.pagination {
  margin-top: 2rem;
}

.page-link {
  color: var(--primary);
  border-radius: 50%;
  margin: 0 5px;
  min-width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px solid #dee2e6;
}

.page-link:hover {
  background-color: var(--primary);
  color: white;
  border-color: var(--primary);
}

.page-item.active .page-link {
  background-color: var(--primary);
  border-color: var(--primary);
  color: white;
  font-weight: bold;
}

.page-item.disabled .page-link {
  opacity: 0.5;
  cursor: not-allowed;
}

/* 반응형 */
@media (max-width: 992px) {
  .carousel-control-prev {
    left: -40px;
  }

  .carousel-control-next {
    right: -40px;
  }
}

@media (max-width: 768px) {
  .carousel-control-prev,
  .carousel-control-next {
    width: 40px;
    height: 40px;
  }

  .carousel-control-prev {
    left: 0;
  }

  .carousel-control-next {
    right: 0;
  }

  .carousel-control-prev-icon,
  .carousel-control-next-icon {
    width: 20px;
    height: 20px;
  }

  .pagination {
    font-size: 0.875rem;
  }

  .page-link {
    min-width: 35px;
    height: 35px;
    margin: 0 2px;
  }
}
</style>
