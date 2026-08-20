<!-- views/PolicyDetailView.vue -->
<template>
  <div class="policy-detail">
    <div class="container">
      <LoadingSpinner v-if="loading" />

      <div v-else-if="policy">
        <!-- 상단 -->
        <div class="d-flex justify-content-between align-items-center mb-4">
          <button @click="$router.back()" class="btn btn-outline-secondary">
            ← 뒤로
          </button>
          <button @click="handleBookmark" class="btn btn-outline-warning">
            {{ isBookmarked ? '⭐ 북마크됨' : '☆ 북마크' }}
          </button>
        </div>

        <!-- 정책 정보 -->
        <div class="card shadow mb-4">
          <div class="card-body p-4">
            <h2 class="mb-3">{{ policy.title }}</h2>
            <p class="text-muted mb-4">{{ policy.organization }}</p>

            <div class="row mb-3">
              <div class="col-md-6">
                <p><strong>📍 지역:</strong> {{ regionDisplay }}</p>
                <p><strong>👥 연령:</strong> {{ ageRangeDisplay }}</p>
              </div>
              <div class="col-md-6">
                <p><strong>📚 학력:</strong> {{ educationDisplay }}</p>
                <p><strong>⏰ 마감:</strong> {{ deadlineDisplay }}</p>
              </div>
            </div>

            <hr>

            <h5 class="mt-4 mb-3">상세 내용</h5>
            <p class="text-muted">{{ policy.content }}</p>

            <a :href="policy.source_url" target="_blank" class="btn btn-primary mt-3">
              더 알아보기 →
            </a>
          </div>
        </div>

        <!-- 후기 섹션 -->
        <div class="reviews-section">
          <div class="d-flex justify-content-between align-items-center mb-3">
            <h4>⭐ 후기 ({{ reviews.length }})</h4>
            <button
              v-if="isAuthenticated"
              class="btn btn-outline-primary"
              @click="showReviewForm = !showReviewForm"
            >
              {{ showReviewForm ? '취소' : '후기 작성' }}
            </button>
          </div>

          <!-- 후기 작성 폼 -->
          <div v-if="showReviewForm" class="review-form card mb-4">
            <div class="card-body">
              <h5 class="mb-3">후기 작성</h5>
              <form @submit.prevent="handleReviewSubmit">
                <div class="mb-3">
                  <label class="form-label">평점</label>
                  <div class="rating-input">
                    <button
                      v-for="star in 5"
                      :key="star"
                      type="button"
                      @click="newReview.rating = star"
                      class="star-button"
                      :class="{ active: star <= newReview.rating }"
                    >
                      ⭐
                    </button>
                  </div>
                </div>
                <div class="mb-3">
                  <label class="form-label">후기 내용</label>
                  <textarea
                    v-model="newReview.content"
                    class="form-control"
                    rows="4"
                    placeholder="정책에 대한 후기를 작성해주세요"
                    required
                  ></textarea>
                </div>
                <button type="submit" class="btn btn-primary">작성하기</button>
              </form>
            </div>
          </div>

          <!-- 후기 목록 -->
          <div class="reviews-list">
            <ReviewItem
              v-for="review in reviews"
              :key="review.id"
              :review="review"
              @edit="handleReviewEdit"
              @delete="handleReviewDelete"
              @helpful="handleReviewHelpful"
            />
          </div>

          <div v-if="reviews.length === 0" class="text-center text-muted py-5">
            <p>아직 후기가 없습니다.</p>
            <small>첫 후기를 작성해보세요!</small>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { usePolicyStore } from '@/stores/policy'
import { useAuthStore } from '@/stores/auth'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'
import ReviewItem from '@/components/policy/ReviewItem.vue'
import { formatRegion, formatAgeRange, formatEducation, formatDeadline } from '@/utils/formatters'

const route = useRoute()
const policyStore = usePolicyStore()
const authStore = useAuthStore()

const showReviewForm = ref(false)
const newReview = ref({
  rating: 5,
  content: ''
})

const policy = computed(() => policyStore.currentPolicy)
const loading = computed(() => policyStore.loading)
const reviews = computed(() => policy.value?.reviews || [])
const isBookmarked = computed(() => policy.value?.is_bookmarked || false)
const isAuthenticated = computed(() => authStore.isAuthenticated)

// 포맷팅된 데이터
const regionDisplay = computed(() => formatRegion(policy.value?.region))
const ageRangeDisplay = computed(() => formatAgeRange(policy.value?.age_min, policy.value?.age_max))
const educationDisplay = computed(() => formatEducation(policy.value?.education))
const deadlineDisplay = computed(() => formatDeadline(policy.value?.application_end))

const handleBookmark = async () => {
  const policyId = parseInt(route.params.id)
  await policyStore.toggleBookmark(policyId)
  await policyStore.fetchPolicy(policyId)
}

  import policyAPI from '@/api/policy'

  const handleReviewSubmit = async () => {
    if (!newReview.value.content.trim()) return

    try {
      const policyId = parseInt(route.params.id)
      await policyAPI.createReview(policyId, {
        rating: newReview.value.rating,
        content: newReview.value.content
      })
      newReview.value = { rating: 5, content: '' }
      showReviewForm.value = false
      await policyStore.fetchPolicy(policyId)
      alert('후기가 작성되었습니다!')
    } catch (error) {
      alert('후기 작성에 실패했습니다.')
    }
  }

  const handleReviewEdit = async ({ id, content, rating }) => {
    try {
      await policyAPI.updateReview(id, { content, rating })
      const policyId = parseInt(route.params.id)
      await policyStore.fetchPolicy(policyId)
      alert('후기가 수정되었습니다!')
    } catch (error) {
      alert('후기 수정에 실패했습니다.')
    }
  }

  const handleReviewDelete = async (reviewId) => {
    try {
      await policyAPI.deleteReview(reviewId)
      const policyId = parseInt(route.params.id)
      await policyStore.fetchPolicy(policyId)
      alert('후기가 삭제되었습니다!')
    } catch (error) {
      alert('후기 삭제에 실패했습니다.')
    }
  }

const handleReviewHelpful = async (reviewId) => {
  try {
    await policyAPI.toggleReviewLike(reviewId)
    const policyId = parseInt(route.params.id)
    await policyStore.fetchPolicy(policyId)
  } catch (error) {
    alert('도움이 돼요 처리에 실패했습니다.')
  }
}

onMounted(async () => {
  const policyId = parseInt(route.params.id)
  await policyStore.fetchPolicy(policyId)
})
</script>

<style scoped>
.policy-detail {
  padding: 2rem 0;
}

.review-form {
  background: #f8f9fa;
}

.rating-input {
  display: flex;
  gap: 8px;
}

.star-button {
  background: none;
  border: none;
  font-size: 1.8rem;
  cursor: pointer;
  padding: 4px;
  filter: grayscale(100%);
  opacity: 0.3;
  transition: all 0.2s;
}

.star-button:hover,
.star-button.active {
  filter: grayscale(0%);
  opacity: 1;
  transform: scale(1.2);
}
</style>
