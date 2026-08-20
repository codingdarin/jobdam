<template>
  <div class="review-item">
    <div class="review-header">
      <div class="review-author-info">
        <div class="d-flex align-items-center gap-2">
          <strong>{{ review.user?.username || '익명' }}</strong>
          <div class="rating-stars">
            <span v-for="star in 5" :key="star" class="star" :class="{ filled: star <= review.rating }">
              ⭐
            </span>
          </div>
          <span class="rating-number">({{ review.rating }}/5)</span>
        </div>
        <small class="text-muted">{{ formatDate(review.created_at) }}</small>
      </div>

      <!-- 작성자만 수정/삭제 가능 -->
      <div v-if="isAuthor" class="review-actions">
        <button @click="handleEdit" class="btn btn-sm btn-outline-secondary me-1" title="수정">
          ✏️
        </button>
        <button @click="handleDelete" class="btn btn-sm btn-outline-danger" title="삭제">
          🗑️
        </button>
      </div>
    </div>

    <!-- 수정 모드 -->
    <div v-if="isEditing" class="edit-form mt-3">
      <div class="mb-2">
        <label class="form-label">평점</label>
        <div class="rating-input">
          <button
            v-for="star in 5"
            :key="star"
            type="button"
            @click="editRating = star"
            class="star-button"
            :class="{ active: star <= editRating }"
          >
            ⭐
          </button>
        </div>
      </div>
      <div class="mb-2">
        <textarea
          v-model="editContent"
          class="form-control"
          rows="3"
          placeholder="후기를 작성해주세요"
        ></textarea>
      </div>
      <div class="d-flex gap-2">
        <button @click="handleSave" class="btn btn-primary btn-sm">저장</button>
        <button @click="cancelEdit" class="btn btn-outline-secondary btn-sm">취소</button>
      </div>
    </div>

    <!-- 일반 모드 -->
    <div v-else class="review-content mt-3">
      <p class="mb-0">{{ review.content }}</p>
    </div>

    <!-- 도움이 됨 버튼 (선택 사항) -->
    <div v-if="!isEditing" class="review-footer mt-2">
      <button @click="handleHelpful" class="btn-helpful" :class="{ active: review.is_liked }">
        👍 도움이 돼요 <span v-if="review.like_count > 0">({{ review.like_count }})</span>
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useAuthStore } from '@/stores/auth'

const props = defineProps({
  review: {
    type: Object,
    required: true
  }
})

const emit = defineEmits(['edit', 'delete', 'helpful'])

const authStore = useAuthStore()
const isEditing = ref(false)
const editContent = ref(props.review.content)
const editRating = ref(props.review.rating)

const isAuthor = computed(() => {
  return authStore.user?.id === props.review.user?.id
})

const formatDate = (dateString) => {
  if (!dateString) return ''

  const date = new Date(dateString)
  const now = new Date()
  const diffMs = now - date
  const diffDays = Math.floor(diffMs / (1000 * 60 * 60 * 24))

  if (diffDays < 1) {
    return '오늘'
  } else if (diffDays < 7) {
    return `${diffDays}일 전`
  } else if (diffDays < 30) {
    const weeks = Math.floor(diffDays / 7)
    return `${weeks}주 전`
  } else {
    return date.toLocaleDateString('ko-KR')
  }
}

const handleEdit = () => {
  isEditing.value = true
  editContent.value = props.review.content
  editRating.value = props.review.rating
}

const handleSave = () => {
  if (editContent.value.trim() && editRating.value) {
    emit('edit', {
      id: props.review.id,
      content: editContent.value,
      rating: editRating.value
    })
    isEditing.value = false
  }
}

const cancelEdit = () => {
  isEditing.value = false
  editContent.value = props.review.content
  editRating.value = props.review.rating
}

const handleDelete = () => {
  if (confirm('후기를 삭제하시겠습니까?')) {
    emit('delete', props.review.id)
  }
}

const handleHelpful = () => {
  emit('helpful', props.review.id)
}
</script>

<style scoped>
.review-item {
  padding: 20px;
  border: 2px solid #f0f0f0;
  border-radius: 8px;
  background: white;
  margin-bottom: 15px;
  transition: all 0.3s ease;
}

.review-item:hover {
  border-color: var(--secondary);
  box-shadow: 0 4px 12px rgba(0,0,0,0.08);
}

.review-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
}

.review-author-info {
  flex: 1;
}

.rating-stars {
  display: inline-flex;
  gap: 2px;
}

.star {
  font-size: 1rem;
  filter: grayscale(100%);
  opacity: 0.3;
}

.star.filled {
  filter: grayscale(0%);
  opacity: 1;
}

.rating-number {
  font-size: 0.9rem;
  color: #666;
  font-weight: 600;
}

.review-actions {
  display: flex;
  gap: 4px;
}

.review-content {
  color: #333;
  line-height: 1.7;
  white-space: pre-wrap;
  word-break: break-word;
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

.review-footer {
  display: flex;
  align-items: center;
  padding-top: 12px;
  border-top: 1px solid #f0f0f0;
}

.btn-helpful {
  background: none;
  border: 1px solid #e0e0e0;
  padding: 6px 14px;
  border-radius: 20px;
  font-size: 0.85rem;
  color: #666;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-helpful:hover {
  background: #f8f9fa;
  border-color: var(--secondary);
}

.btn-helpful.active {
  background: var(--secondary);
  color: white;
  border-color: var(--secondary);
}

@media (max-width: 576px) {
  .review-item {
    padding: 15px;
  }

  .review-header {
    flex-direction: column;
    gap: 10px;
  }

  .review-author-info {
    width: 100%;
  }

  .review-actions {
    align-self: flex-end;
  }
}
</style>
