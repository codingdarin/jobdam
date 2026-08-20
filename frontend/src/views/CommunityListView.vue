<!-- views/CommunityListView.vue -->
<template>
  <div class="community-list">
    <!-- Wall Section - 전단지 게시판 -->
    <section class="wall-section">
      <div class="container">
        <div class="wall-header">
          <h2 class="section-title">
            {{ filters.my ? '내가 작성한 전단지들 ✍️' : '벽에 붙은 전단지들 📌' }}
          </h2>
          <div class="d-flex gap-2">
            <router-link
              v-if="filters.my"
              to="/community"
              class="btn btn-outline-light btn-lg"
            >
              전체 보기
            </router-link>
            <router-link
              v-if="isAuthenticated"
              to="/community/create"
              class="btn btn-primary btn-lg"
            >
              전단지 붙이기
            </router-link>
          </div>
        </div>

        <!-- 정렬 및 카테고리 필터 -->
        <div class="d-flex align-items-center justify-content-between mb-3">
          <div>
            <label class="small text-white me-2">정렬</label>
            <select v-model="filters.ordering" class="form-select d-inline-block w-auto" @change="handleFilterChange">
              <option value="-created_at">최신순</option>
              <option value="created_at">오래된 순</option>
              <option value="-view_count">인기순</option>
              <option value="-comment_count">댓글 많은 순</option>
            </select>
          </div>
        </div>

        <!-- 카테고리 필터 -->
        <div class="category-filters">
          <button
            type="button"
            class="filter-btn"
            :class="{ active: filters.category === '' }"
            @click="setCategory('')"
          >
            전체
          </button>
          <button
            type="button"
            class="filter-btn tip-filter"
            :class="{ active: filters.category === 'info' }"
            @click="setCategory('info')"
          >
            💡 팁
          </button>
          <button
            type="button"
            class="filter-btn question-filter"
            :class="{ active: filters.category === 'question' }"
            @click="setCategory('question')"
          >
            ❓ 질문
          </button>
          <button
            type="button"
            class="filter-btn success-filter"
            :class="{ active: filters.category === 'success' }"
            @click="setCategory('success')"
          >
            🎉 성공후기
          </button>
          <button
            type="button"
            class="filter-btn review-filter"
            :class="{ active: filters.category === 'review' }"
            @click="setCategory('review')"
          >
            💬 잡담
          </button>
        </div>

        <!-- 로딩 -->
        <LoadingSpinner v-if="loading && currentPage === 1" />

        <!-- Carousel 페이지네이션 -->
        <div v-else-if="paginatedPosts.length > 0" class="carousel-wrapper">
          <!-- 페이지 정보 -->
          <div class="page-info text-center mb-3">
            <span class="badge bg-primary">
              {{ currentPage }} / {{ totalPages }} 페이지
            </span>
            <span class="text-white ms-2">
              (총 {{ totalCount }}개)
            </span>
          </div>

          <!-- Carousel -->
          <div id="communityCarousel" class="carousel slide" data-bs-ride="false">
            <div class="carousel-inner">
              <div
                v-for="(pageGroup, pageIndex) in paginatedPosts"
                :key="pageIndex"
                class="carousel-item"
                :class="{ active: pageIndex === currentPage - 1 }"
              >
                <div class="flyers-grid">
                  <router-link
                    v-for="post in pageGroup"
                    :key="post.id"
                    :to="`/community/${post.id}`"
                    class="flyer-card"
                    :class="getCategoryClass(post.category)"
                  >
                    <span v-if="post.is_hot" class="flyer-badge">HOT</span>
                    <span v-else-if="isNew(post.created_at)" class="flyer-badge">NEW</span>

                    <h3 class="flyer-title">{{ post.title }}</h3>
                    <div class="flyer-meta">{{ post.user?.username }} | {{ formatDate(post.created_at) }}</div>
                    <p class="flyer-preview">{{ post.content }}</p>
                    <div class="flyer-stats">
                      <span>💬 {{ post.comment_count || 0 }}</span>
                      <span>👍 {{ post.like_count || 0 }}</span>
                      <span>👁️ {{ post.view_count || 0 }}</span>
                    </div>
                  </router-link>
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
              :disabled="currentPage === totalPages && !communityStore.hasNextPage"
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
            <div class="spinner-border spinner-border-sm text-white" role="status">
              <span class="visually-hidden">Loading...</span>
            </div>
            <span class="text-white ms-2">게시글을 불러오는 중...</span>
          </div>
        </div>

        <!-- 빈 상태 -->
        <div v-else-if="!loading && posts.length === 0" class="empty-state">
          <p v-if="filters.my">아직 작성한 전단지가 없습니다.</p>
          <p v-else>아직 붙은 전단지가 없습니다.</p>
          <router-link
            v-if="isAuthenticated"
            to="/community/create"
            class="btn btn-primary mt-3"
          >
            {{ filters.my ? '전단지 작성하기' : '첫 번째 전단지 붙이기' }}
          </router-link>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { useCommunityStore } from '@/stores/community'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'
import { useRoute, useRouter } from 'vue-router'

const authStore = useAuthStore()
const communityStore = useCommunityStore()
const route = useRoute()
const router = useRouter()

// 한 페이지에 표시할 게시글 개수
const ITEMS_PER_PAGE = 8

// 현재 페이지 (저장된 페이지가 있으면 복원)
const currentPage = ref(communityStore.savedPage || 1)

// 저장된 필터가 있으면 복원, 없으면 기본값
const filters = ref({
  ordering: communityStore.savedFilters.ordering || route.query.ordering || '-created_at',
  category: communityStore.savedFilters.category || route.query.category || '',
  my: route.query.my === 'true' || false // 내 게시글 필터
})

const posts = computed(() => communityStore.posts)
const loading = computed(() => communityStore.loading)
const totalCount = computed(() => communityStore.totalCount || posts.value.length)
const isAuthenticated = computed(() => authStore.isAuthenticated)

// 게시글을 페이지별로 그룹화
const paginatedPosts = computed(() => {
  const result = []
  for (let i = 0; i < posts.value.length; i += ITEMS_PER_PAGE) {
    result.push(posts.value.slice(i, i + ITEMS_PER_PAGE))
  }
  return result
})

// 총 페이지 수
const totalPages = computed(() => {
  if (totalCount.value > 0) {
    return Math.ceil(totalCount.value / ITEMS_PER_PAGE)
  }
  return paginatedPosts.value.length || 1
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

const getCategoryClass = (category) => {
  const categoryMap = {
    'info': 'tip',
    'question': 'question',
    'success': 'success-story',
    'review': 'review'
  }
  return categoryMap[category] || 'tip'
}

const isNew = (dateString) => {
  const postDate = new Date(dateString)
  const now = new Date()
  const diffHours = (now - postDate) / (1000 * 60 * 60)
  return diffHours < 24
}

const formatDate = (dateString) => {
  const date = new Date(dateString)
  const now = new Date()
  const diffMs = now - date
  const diffHours = Math.floor(diffMs / (1000 * 60 * 60))
  const diffDays = Math.floor(diffMs / (1000 * 60 * 60 * 24))

  if (diffHours < 1) {
    const diffMins = Math.floor(diffMs / (1000 * 60))
    return `${diffMins}분 전`
  } else if (diffHours < 24) {
    return `${diffHours}시간 전`
  } else if (diffDays < 7) {
    return `${diffDays}일 전`
  } else {
    return date.toLocaleDateString('ko-KR')
  }
}

// 백엔드 API로 필터링하기 위한 파라미터 변환
const buildQueryParams = () => {
  const params = {}
  if (filters.value.ordering) params.ordering = filters.value.ordering
  if (filters.value.category) params.category = filters.value.category
  if (filters.value.my) params.my = 'true' // 내 게시글 필터
  return params
}

// 페이지 이동
const goToPage = async (page) => {
  if (page < 1 || page > totalPages.value) return

  // 필요한 경우 충분한 데이터가 있을 때까지 로드
  const neededItems = page * ITEMS_PER_PAGE
  while (posts.value.length < neededItems && communityStore.hasNextPage && !loading.value) {
    await communityStore.fetchMorePosts(buildQueryParams())
  }

  // 데이터 로드 후 페이지 이동
  currentPage.value = page
  communityStore.savePage(page)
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

// 카테고리 설정
const setCategory = (cat) => {
  filters.value.category = cat
  handleFilterChange()
}

// 필터 변경 처리
const handleFilterChange = async () => {
  currentPage.value = 1
  communityStore.savePage(1)
  communityStore.saveFilters(filters.value)

  const q = {}
  if (filters.value.ordering) q.ordering = filters.value.ordering
  if (filters.value.category) q.category = filters.value.category
  if (filters.value.my) q.my = 'true'

  await router.replace({ query: q })
}

// 이전 필터 저장 (변경 감지용)
let previousFilters = { ...filters.value }

// 쿼리 변경을 관찰하여 게시글 목록 갱신
watch(() => route.query, async (q) => {
  const newFilters = {
    ordering: q.ordering || communityStore.savedFilters.ordering || '-created_at',
    category: q.category || communityStore.savedFilters.category || '',
    my: q.my === 'true' || false
  }

  // 필터가 실제로 변경되었는지 확인
  const filtersChanged =
    previousFilters.ordering !== newFilters.ordering ||
    previousFilters.category !== newFilters.category ||
    previousFilters.my !== newFilters.my

  filters.value = newFilters
  previousFilters = { ...newFilters }

  // 상태 저장
  communityStore.saveFilters(filters.value)

  // 데이터 로드
  if (filtersChanged) {
    // 필터가 변경된 경우에만 1페이지로 리셋
    currentPage.value = 1
    communityStore.savePage(1)
  } else {
    // 필터가 변경되지 않았으면 저장된 페이지 복원 (뒤로가기)
    currentPage.value = communityStore.savedPage || 1
  }

  await communityStore.fetchPosts(buildQueryParams())

  // 복원된 페이지로 이동하기 위해 필요한 데이터 로드
  if (currentPage.value > 1) {
    const neededItems = currentPage.value * ITEMS_PER_PAGE
    while (posts.value.length < neededItems && communityStore.hasNextPage && !loading.value) {
      await communityStore.fetchMorePosts(buildQueryParams())
    }
  }
}, { immediate: true })
</script>

<style scoped>
.community-list {
  padding: 0;
  margin-top: -2rem;
}

/* Wall Section - 전단지들 */
.wall-section {
  background:
    url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400"><rect fill="%236C7A89" width="400" height="400"/><g fill="%23555" opacity="0.1"><circle cx="50" cy="50" r="20"/><circle cx="150" cy="100" r="15"/><circle cx="250" cy="80" r="25"/><circle cx="350" cy="150" r="18"/></g></svg>'),
    var(--wall-gray);
  padding: 80px 0;
  min-height: 100vh;
}

.wall-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 40px;
  flex-wrap: wrap;
  gap: 20px;
}

.section-title {
  color: white;
  font-size: 2.5rem;
  margin: 0;
  text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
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
  color: white;
  background-color: rgba(255, 255, 255, 0.2);
  border-radius: 50%;
  margin: 0 5px;
  min-width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px solid rgba(255, 255, 255, 0.3);
}

.page-link:hover {
  background-color: white;
  color: var(--wall-gray);
  border-color: white;
}

.page-item.active .page-link {
  background-color: white;
  border-color: white;
  color: var(--wall-gray);
  font-weight: bold;
}

.page-item.disabled .page-link {
  opacity: 0.5;
  cursor: not-allowed;
}

/* Category Filters */
.category-filters {
  display: flex;
  gap: 15px;
  margin-bottom: 50px;
  flex-wrap: wrap;
}

.filter-btn {
  padding: 10px 25px;
  border: 2px solid white;
  background: rgba(255, 255, 255, 0.2);
  color: white;
  border-radius: 25px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  backdrop-filter: blur(10px);
}

.filter-btn:hover,
.filter-btn.active {
  background: white;
  color: var(--wall-gray);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0,0,0,0.2);
}

.tip-filter.active {
  background: var(--tip);
  border-color: var(--tip);
}

.question-filter.active {
  background: var(--question);
  border-color: var(--question);
}

.success-filter.active {
  background: var(--success-story);
  border-color: var(--success-story);
}

.review-filter.active {
  background: var(--review);
  border-color: var(--review);
}

/* Flyers Grid */
.flyers-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 30px;
  padding: 20px 40px;
}

/* 전단지 카드 */
.flyer-card {
  background: url('@/assets/메모지.png') center/contain no-repeat;
  background-size: 100% 100%;
  padding: 30px;
  transition: all 0.3s ease;
  cursor: pointer;
  position: relative;
  text-decoration: none;
  display: block;
}

.flyer-card:hover {
  transform: translateY(-8px);
  z-index: 10;
}

.flyer-title {
  font-size: 1.3rem;
  font-weight: bold;
  margin: 20px 0 10px;
  color: #333;
}

.flyer-meta {
  font-size: 0.9rem;
  color: #666;
  margin-bottom: 15px;
}

.flyer-preview {
  color: #555;
  line-height: 1.6;
  margin-bottom: 15px;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.flyer-stats {
  display: flex;
  gap: 15px;
  font-size: 0.9rem;
  color: #777;
}

.flyer-badge {
  position: absolute;
  top: 15px;
  right: 15px;
  background: var(--primary);
  color: white;
  padding: 5px 12px;
  border-radius: 15px;
  font-size: 0.75rem;
  font-weight: bold;
}

/* Empty State */
.empty-state {
  text-align: center;
  color: white;
  padding: 80px 20px;
}

.empty-state p {
  font-size: 1.5rem;
  margin-bottom: 20px;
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
  .section-title {
    font-size: 2rem;
  }

  .wall-header {
    flex-direction: column;
    align-items: flex-start;
  }

  .flyers-grid {
    grid-template-columns: 1fr;
  }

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
