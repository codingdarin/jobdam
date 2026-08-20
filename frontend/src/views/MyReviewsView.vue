<!-- views/MyReviewsView.vue -->
<template>
  <div class="my-reviews">
    <div class="container">
      <div class="page-header mb-4">
        <div class="d-flex align-items-center justify-content-between">
          <div>
            <h2>✍️ 내가 작성한 후기</h2>
            <p class="text-muted">총 {{ reviews.length }}개의 후기</p>
          </div>
          <button @click="$router.back()" class="btn btn-outline-secondary">
            ← 뒤로
          </button>
        </div>
      </div>

      <!-- 로딩 상태 -->
      <LoadingSpinner v-if="loading" />

      <!-- 후기 목록 -->
      <div v-else-if="reviews.length > 0" class="reviews-grid">
        <div v-for="review in reviews" :key="review.id" class="review-card">
          <div class="card shadow-sm h-100">
            <div class="card-body">
              <!-- 평점 -->
              <div class="rating mb-3">
                <span v-for="star in 5" :key="star" class="star">
                  {{ star <= review.rating ? '⭐' : '☆' }}
                </span>
                <span class="rating-text ms-2">{{ review.rating }}.0</span>
              </div>

              <!-- 정책 정보 -->
              <h5 class="card-title mb-2">
                <router-link :to="`/policies/${review.policy}`" class="policy-link">
                  정책 보기 →
                </router-link>
              </h5>

              <!-- 후기 내용 -->
              <p class="review-content">{{ review.content }}</p>

              <!-- 메타 정보 -->
              <div class="review-meta">
                <small class="text-muted">
                  {{ formatDate(review.created_at) }}
                </small>
                <span class="ms-3">
                  <small class="text-success">
                    👍 도움이 돼요 {{ review.like_count || 0 }}
                  </small>
                </span>
              </div>

              <!-- 액션 버튼 -->
              <div class="mt-3 d-flex gap-2">
                <button @click="handleEdit(review)" class="btn btn-sm btn-outline-primary">
                  수정
                </button>
                <button @click="handleDelete(review.id)" class="btn btn-sm btn-outline-danger">
                  삭제
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 빈 상태 -->
      <div v-else class="empty-state text-center py-5">
        <div class="mb-4">
          <span style="font-size: 4rem;">📝</span>
        </div>
        <h4 class="mb-3">작성한 후기가 없습니다</h4>
        <p class="text-muted mb-4">
          정책을 이용하고 후기를 작성해보세요!
        </p>
        <router-link to="/policies" class="btn btn-primary">
          정책 둘러보기
        </router-link>
      </div>

      <!-- 수정 모달 -->
      <div v-if="showEditModal" class="modal-backdrop" @click.self="closeEditModal">
        <div class="modal-dialog modal-dialog-centered">
          <div class="modal-content">
            <div class="modal-header">
              <h5 class="modal-title">후기 수정</h5>
              <button type="button" class="btn-close" @click="closeEditModal"></button>
            </div>
            <div class="modal-body">
              <div class="mb-3">
                <label class="form-label">평점</label>
                <div class="rating-input">
                  <button
                    v-for="star in 5"
                    :key="star"
                    type="button"
                    @click="editingReview.rating = star"
                    class="star-button"
                    :class="{ active: star <= editingReview.rating }"
                  >
                    ⭐
                  </button>
                </div>
              </div>
              <div class="mb-3">
                <label class="form-label">후기 내용</label>
                <textarea
                  v-model="editingReview.content"
                  class="form-control"
                  rows="4"
                  required
                ></textarea>
              </div>
            </div>
            <div class="modal-footer">
              <button type="button" class="btn btn-secondary" @click="closeEditModal">
                취소
              </button>
              <button type="button" class="btn btn-primary" @click="submitEdit">
                수정하기
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'
import policyAPI from '@/api/policy'

const router = useRouter()

const loading = ref(true)
const reviews = ref([])
const showEditModal = ref(false)
const editingReview = ref({
  id: null,
  rating: 5,
  content: ''
})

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

const loadReviews = async () => {
  loading.value = true
  try {
    const response = await policyAPI.getMyReviews()
    if (response?.data?.results) {
      reviews.value = response.data.results
    }
  } catch (error) {
    alert('후기를 불러오는데 실패했습니다.')
  } finally {
    loading.value = false
  }
}

const handleEdit = (review) => {
  editingReview.value = {
    id: review.id,
    rating: review.rating,
    content: review.content
  }
  showEditModal.value = true
}

const closeEditModal = () => {
  showEditModal.value = false
  editingReview.value = {
    id: null,
    rating: 5,
    content: ''
  }
}

const submitEdit = async () => {
  try {
    await policyAPI.updateReview(editingReview.value.id, {
      rating: editingReview.value.rating,
      content: editingReview.value.content
    })
    alert('후기가 수정되었습니다!')
    closeEditModal()
    await loadReviews()
  } catch (error) {
    alert('후기 수정에 실패했습니다.')
  }
}

const handleDelete = async (reviewId) => {
  if (!confirm('정말 이 후기를 삭제하시겠습니까?')) return

  try {
    await policyAPI.deleteReview(reviewId)
    alert('후기가 삭제되었습니다!')
    await loadReviews()
  } catch (error) {
    alert('후기 삭제에 실패했습니다.')
  }
}

onMounted(() => {
  loadReviews()
})
</script>

<style scoped>
.my-reviews {
  padding: 2rem 0;
  min-height: 80vh;
}

.page-header h2 {
  color: #333;
  font-weight: bold;
}

.reviews-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 1.5rem;
  margin-top: 2rem;
}

.review-card {
  transition: transform 0.3s ease;
}

.review-card:hover {
  transform: translateY(-5px);
}

.card {
  border: none;
  border-radius: 12px;
}

.rating {
  display: flex;
  align-items: center;
}

.star {
  font-size: 1.2rem;
}

.rating-text {
  font-weight: 600;
  color: #f59e0b;
}

.policy-link {
  color: var(--primary);
  text-decoration: none;
  font-weight: 600;
  transition: color 0.3s ease;
}

.policy-link:hover {
  color: var(--secondary);
}

.review-content {
  color: #555;
  line-height: 1.6;
  margin-bottom: 1rem;
}

.review-meta {
  border-top: 1px solid #e0e0e0;
  padding-top: 0.75rem;
}

.empty-state {
  background: white;
  border-radius: 12px;
  padding: 3rem;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

/* 모달 스타일 */
.modal-backdrop {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1050;
}

.modal-dialog {
  max-width: 500px;
  width: 90%;
}

.modal-content {
  background: white;
  border-radius: 20px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
  overflow: hidden;
}

.modal-header {
  background: white;
  border-bottom: 1px solid #dee2e6;
  padding: 1.5rem 2rem;
}

.modal-body {
  background: white;
  padding: 2rem;
}

.modal-footer {
  background: white;
  border-top: 1px solid #dee2e6;
  padding: 1.25rem 2rem;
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

.d-flex.gap-2 {
  gap: 0.5rem;
}

@media (max-width: 768px) {
  .reviews-grid {
    grid-template-columns: 1fr;
  }

  .page-header {
    flex-direction: column;
    align-items: flex-start !important;
  }

  .page-header .btn {
    margin-top: 1rem;
  }
}
</style>
