<!-- views/BookmarksView.vue -->
<template>
  <div class="bookmarks">
    <div class="container">
      <div class="page-header mb-4">
        <h2>📑 북마크</h2>
        <p class="text-muted">내가 저장한 목록</p>
      </div>

      <!-- 탭 -->
      <div class="tabs mb-4">
        <button
          @click="activeTab = 'policy'"
          :class="['tab-button', { active: activeTab === 'policy' }]"
        >
          📋 정책 ({{ policyBookmarks.length }})
        </button>
        <button
          @click="activeTab = 'job'"
          :class="['tab-button', { active: activeTab === 'job' }]"
        >
          💼 채용공고 ({{ jobBookmarks.length }})
        </button>
      </div>

      <LoadingSpinner v-if="loading" />

      <div v-else>
        <!-- 정책 북마크 -->
        <div v-if="activeTab === 'policy'">
          <div v-if="policyBookmarks.length > 0" class="row">
            <div v-for="bookmark in policyBookmarks" :key="bookmark.id" class="col-md-6 col-lg-4 mb-4">
              <div class="bookmark-card">
                <PolicyCard :policy="bookmark.policy" />
                <div class="bookmark-actions mt-2">
                  <small class="text-muted">
                    {{ formatDate(bookmark.created_at) }}
                  </small>
                  <button
                    @click="handleRemovePolicyBookmark(bookmark.policy.id)"
                    class="btn btn-sm btn-outline-danger ms-2"
                  >
                    북마크 해제
                  </button>
                </div>
              </div>
            </div>
          </div>

          <div v-else class="empty-state">
            <div class="text-center py-5">
              <h3 class="mb-3">📌 북마크한 정책이 없습니다</h3>
              <p class="text-muted mb-4">
                관심 있는 정책을 북마크하여 나중에 쉽게 찾아보세요
              </p>
              <router-link to="/policies" class="btn btn-primary">
                정책 둘러보기
              </router-link>
            </div>
          </div>
        </div>

        <!-- 채용공고 북마크 -->
        <div v-if="activeTab === 'job'">
          <div v-if="jobBookmarks.length > 0" class="row">
            <div v-for="bookmark in jobBookmarks" :key="bookmark.id" class="col-md-6 col-lg-4 mb-4">
              <div class="bookmark-card">
                <JobCard :job="bookmark.job" />
                <div class="bookmark-actions mt-2">
                  <small class="text-muted">
                    {{ formatDate(bookmark.created_at) }}
                  </small>
                  <button
                    @click="handleRemoveJobBookmark(bookmark.job.id)"
                    class="btn btn-sm btn-outline-danger ms-2"
                  >
                    북마크 해제
                  </button>
                </div>
              </div>
            </div>
          </div>

          <div v-else class="empty-state">
            <div class="text-center py-5">
              <h3 class="mb-3">📌 북마크한 채용공고가 없습니다</h3>
              <p class="text-muted mb-4">
                관심 있는 채용공고를 북마크하여 나중에 쉽게 찾아보세요
              </p>
              <router-link to="/jobs" class="btn btn-primary">
                채용공고 둘러보기
              </router-link>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { usePolicyStore } from '@/stores/policy'
import { useJobStore } from '@/stores/job'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'
import PolicyCard from '@/components/policy/PolicyCard.vue'
import JobCard from '@/components/job/JobCard.vue'
import { formatDate } from '@/utils/formatters'

const policyStore = usePolicyStore()
const jobStore = useJobStore()

const activeTab = ref('policy')

const policyBookmarks = computed(() => policyStore.bookmarks)
const jobBookmarks = computed(() => jobStore.bookmarks)
const loading = computed(() => policyStore.loading || jobStore.loading)

const handleRemovePolicyBookmark = async (policyId) => {
  if (confirm('북마크를 해제하시겠습니까?')) {
    await policyStore.toggleBookmark(policyId)
  }
}

const handleRemoveJobBookmark = async (jobId) => {
  if (confirm('북마크를 해제하시겠습니까?')) {
    await jobStore.toggleBookmark(jobId)
  }
}

onMounted(async () => {
  await Promise.all([
    policyStore.fetchBookmarks(),
    jobStore.fetchBookmarks()
  ])
})
</script>

<style scoped>
.bookmarks {
  padding: 2rem 0;
}

.page-header {
  text-align: center;
  margin-bottom: 3rem;
}

.page-header h2 {
  margin-bottom: 0.5rem;
}

.bookmark-card {
  position: relative;
}

.bookmark-actions {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 12px;
  background: #f8f9fa;
  border-radius: 6px;
}

.empty-state {
  min-height: 400px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.d-flex.gap-3 {
  gap: 1rem;
}

.tabs {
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
</style>
