<template>
  <div class="comment-item">
    <div class="d-flex justify-content-between align-items-start mb-2">
      <div class="comment-author">
        <strong>{{ comment.user?.username || '익명' }}</strong>
        <small class="text-muted ms-2">{{ formatDate(comment.created_at) }}</small>
      </div>

      <!-- 작성자만 수정/삭제 가능 -->
      <div v-if="isAuthor" class="comment-actions">
        <button @click="handleEdit" class="btn btn-sm btn-outline-secondary me-1" title="수정">
          ✏️
        </button>
        <button @click="handleDelete" class="btn btn-sm btn-outline-danger" title="삭제">
          🗑️
        </button>
      </div>
    </div>

    <!-- 수정 모드 -->
    <div v-if="isEditing" class="edit-form">
      <div class="input-group">
        <input
          type="text"
          class="form-control"
          v-model="editContent"
          @keyup.enter="handleSave"
          @keyup.esc="cancelEdit"
          placeholder="댓글을 입력하세요"
        >
        <button @click="handleSave" class="btn btn-primary btn-sm">저장</button>
        <button @click="cancelEdit" class="btn btn-outline-secondary btn-sm">취소</button>
      </div>
    </div>

    <!-- 일반 모드 -->
    <p v-else class="comment-content mb-0">{{ comment.content }}</p>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useAuthStore } from '@/stores/auth'

const props = defineProps({
  comment: {
    type: Object,
    required: true
  }
})

const emit = defineEmits(['edit', 'delete'])

const authStore = useAuthStore()
const isEditing = ref(false)
const editContent = ref(props.comment.content)

const isAuthor = computed(() => {
  return authStore.user?.id === props.comment.user?.id
})

const formatDate = (dateString) => {
  if (!dateString) return ''

  const date = new Date(dateString)
  const now = new Date()
  const diffMs = now - date
  const diffMins = Math.floor(diffMs / (1000 * 60))
  const diffHours = Math.floor(diffMs / (1000 * 60 * 60))
  const diffDays = Math.floor(diffMs / (1000 * 60 * 60 * 24))

  if (diffMins < 1) {
    return '방금 전'
  } else if (diffMins < 60) {
    return `${diffMins}분 전`
  } else if (diffHours < 24) {
    return `${diffHours}시간 전`
  } else if (diffDays < 7) {
    return `${diffDays}일 전`
  } else {
    return date.toLocaleDateString('ko-KR')
  }
}

const handleEdit = () => {
  isEditing.value = true
  editContent.value = props.comment.content
}

const handleSave = () => {
  if (editContent.value.trim()) {
    emit('edit', { id: props.comment.id, content: editContent.value })
    isEditing.value = false
  }
}

const cancelEdit = () => {
  isEditing.value = false
  editContent.value = props.comment.content
}

const handleDelete = () => {
  if (confirm('댓글을 삭제하시겠습니까?')) {
    emit('delete', props.comment.id)
  }
}
</script>

<style scoped>
.comment-item {
  padding: 15px;
  border-bottom: 1px solid #eee;
  transition: background-color 0.2s;
}

.comment-item:hover {
  background-color: #f8f9fa;
}

.comment-item:last-child {
  border-bottom: none;
}

.comment-author {
  display: flex;
  align-items: center;
}

.comment-content {
  color: #333;
  line-height: 1.6;
  white-space: pre-wrap;
  word-break: break-word;
}

.comment-actions {
  display: flex;
  gap: 4px;
}

.edit-form .input-group {
  display: flex;
  gap: 8px;
}

.edit-form input {
  flex: 1;
}
</style>
