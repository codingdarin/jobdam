<!-- views/CommunityDetailView.vue -->
<template>
  <div class="community-detail">
    <div class="container">
      <button @click="$router.back()" class="btn btn-outline-secondary mb-4">
        ← 뒤로
      </button>

      <LoadingSpinner v-if="loading" />

      <div v-else-if="post">
        <!-- 게시글 -->
        <div class="card shadow mb-4">
          <div class="card-body p-4">
            <div class="d-flex justify-content-between align-items-start mb-3">
              <div>
                <h3 class="mb-2">{{ post.title }}</h3>
                <small class="text-muted">
                  {{ post.user?.username }} | {{ formatDate(post.created_at) }}
                </small>
              </div>
              <span class="badge bg-primary">{{ getCategoryLabel(post.category) }}</span>
            </div>

            <hr>

            <!-- 수정 모드 -->
            <div v-if="isEditing" class="mb-3">
              <div class="mb-3">
                <label class="form-label">제목</label>
                <input
                  type="text"
                  class="form-control"
                  v-model="editForm.title"
                  required
                >
              </div>
              <div class="mb-3">
                <label class="form-label">내용</label>
                <textarea
                  class="form-control"
                  rows="10"
                  v-model="editForm.content"
                  required
                ></textarea>
              </div>
              <div class="mb-3">
                <label class="form-label">카테고리</label>
                <select class="form-select" v-model="editForm.category" required>
                  <option value="info">💡 팁</option>
                  <option value="question">❓ 질문</option>
                  <option value="success">🎉 성공후기</option>
                  <option value="review">💬 잡담</option>
                </select>
              </div>
              <div class="d-flex gap-2">
                <button @click="handleUpdateSubmit" class="btn btn-primary" :disabled="isSubmitting">
                  {{ isSubmitting ? '저장 중...' : '저장' }}
                </button>
                <button @click="cancelEdit" class="btn btn-outline-secondary">취소</button>
              </div>
            </div>

            <!-- 일반 보기 모드 -->
            <div v-else class="post-content mb-3">
              <p>{{ post.content }}</p>
              <img v-if="post.image" :src="post.image" class="img-fluid rounded mt-3" alt="게시글 이미지">
            </div>

            <!-- 작성자만 수정/삭제 가능 -->
            <div v-if="isAuthor && !isEditing" class="mt-3">
              <button @click="startEdit" class="btn btn-outline-primary btn-sm me-2">수정</button>
              <button @click="handleDelete" class="btn btn-outline-danger btn-sm">삭제</button>
            </div>
          </div>
        </div>

        <!-- 댓글 -->
        <div class="comments-section">
          <h5 class="mb-3">💬 댓글 ({{ comments.length }})</h5>

          <!-- 댓글 작성 -->
          <div v-if="isAuthenticated" class="mb-4">
            <form @submit.prevent="handleCommentSubmit">
              <div class="input-group">
                <input
                  type="text"
                  class="form-control"
                  v-model="newComment"
                  placeholder="댓글을 입력하세요"
                  required
                >
                <button type="submit" class="btn btn-primary" :disabled="isSubmittingComment">
                  {{ isSubmittingComment ? '작성 중...' : '작성' }}
                </button>
              </div>
            </form>
          </div>

          <!-- 댓글 목록 -->
          <div class="comments-list">
            <CommentItem
              v-for="comment in comments"
              :key="comment.id"
              :comment="comment"
              @edit="handleCommentEdit"
              @delete="handleCommentDelete"
            />
          </div>

          <div v-if="comments.length === 0" class="text-center text-muted py-4">
            첫 댓글을 남겨보세요!
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useCommunityStore } from '@/stores/community'
import { useAuthStore } from '@/stores/auth'
import LoadingSpinner from '@/components/common/LoadingSpinner.vue'
import CommentItem from '@/components/community/CommentItem.vue'
import communityAPI from '@/api/community'

const route = useRoute()
const router = useRouter()
const communityStore = useCommunityStore()
const authStore = useAuthStore()

const newComment = ref('')
const isSubmittingComment = ref(false)
const isEditing = ref(false)
const isSubmitting = ref(false)
const editForm = ref({
  title: '',
  content: '',
  category: ''
})

const post = computed(() => communityStore.currentPost)
const loading = computed(() => communityStore.loading)
const comments = computed(() => post.value?.comments || [])
const isAuthenticated = computed(() => authStore.isAuthenticated)
const isAuthor = computed(() => {
  return authStore.user?.id === post.value?.user?.id
})

const getCategoryLabel = (category) => {
  const labels = {
    success: '취업성공',
    question: '질문',
    info: '정보공유'
  }
  return labels[category] || category
}

const formatDate = (dateString) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString('ko-KR', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
}

const startEdit = () => {
  if (!post.value) return

  editForm.value = {
    title: post.value.title,
    content: post.value.content,
    category: post.value.category
  }
  isEditing.value = true
}

const cancelEdit = () => {
  isEditing.value = false
  editForm.value = {
    title: '',
    content: '',
    category: ''
  }
}

const handleUpdateSubmit = async () => {
  if (!editForm.value.title.trim() || !editForm.value.content.trim()) {
    alert('제목과 내용을 입력해주세요.')
    return
  }

  if (isSubmitting.value) return

  try {
    isSubmitting.value = true
    const postId = parseInt(route.params.id)

    await communityAPI.updatePost(postId, {
      title: editForm.value.title,
      content: editForm.value.content,
      category: editForm.value.category
    })

    await communityStore.fetchPost(postId)
    isEditing.value = false
    alert('게시글이 수정되었습니다.')
  } catch (error) {
    console.error('Update post error:', error)
    alert('게시글 수정에 실패했습니다.')
  } finally {
    isSubmitting.value = false
  }
}

const handleDelete = async () => {
  if (confirm('정말 삭제하시겠습니까?')) {
    const postId = parseInt(route.params.id)
    await communityStore.deletePost(postId)
    router.push('/community')
  }
}

const handleCommentSubmit = async () => {
  if (!newComment.value.trim()) return
  if (isSubmittingComment.value) return

  try {
    isSubmittingComment.value = true
    const postId = parseInt(route.params.id)

    await communityAPI.createComment(postId, {
      content: newComment.value
    })

    newComment.value = ''
    await communityStore.fetchPost(postId)
  } catch (error) {
    alert('댓글 작성에 실패했습니다.')
  } finally {
    isSubmittingComment.value = false
  }
}

const handleCommentEdit = async ({ id, content }) => {
  try {
    await communityAPI.updateComment(id, { content })
    const postId = parseInt(route.params.id)
    await communityStore.fetchPost(postId)
  } catch (error) {
    alert('댓글 수정에 실패했습니다.')
  }
}

const handleCommentDelete = async (commentId) => {
  try {
    await communityAPI.deleteComment(commentId)
    const postId = parseInt(route.params.id)
    await communityStore.fetchPost(postId)
  } catch (error) {
    alert('댓글 삭제에 실패했습니다.')
  }
}

onMounted(async () => {
  const postId = parseInt(route.params.id)
  await communityStore.fetchPost(postId)
})
</script>

<style scoped>
.community-detail {
  padding: 2rem 0;
}

.post-content {
  line-height: 1.8;
  white-space: pre-wrap;
}

.comments-list {
  background: white;
  border-radius: 8px;
  overflow: hidden;
}
</style>
