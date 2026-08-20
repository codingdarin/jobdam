<!-- views/CommunityCreateView.vue -->
<template>
  <div class="community-create">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-md-8">
          <div class="card shadow">
            <div class="card-body p-4">
              <h3 class="mb-4">글쓰기</h3>

              <form @submit.prevent="handleSubmit">
                <div class="mb-3">
                  <label class="form-label">카테고리</label>
                  <select class="form-select" v-model="formData.category" required>
                    <option value="">선택하세요</option>
                    <option value="info">💡 팁</option>
                    <option value="question">❓ 질문</option>
                    <option value="success">🎉 성공후기</option>
                    <option value="review">💬 잡담</option>
                  </select>
                </div>

                <div class="mb-3">
                  <label class="form-label">제목</label>
                  <input
                    type="text"
                    class="form-control"
                    v-model="formData.title"
                    placeholder="제목을 입력하세요"
                    required
                  >
                </div>

                <div class="mb-3">
                  <label class="form-label">내용</label>
                  <textarea
                    class="form-control"
                    rows="10"
                    v-model="formData.content"
                    placeholder="내용을 입력하세요"
                    required
                  ></textarea>
                </div>

                <div class="mb-3">
                  <label class="form-label">이미지</label>
                  <input
                    type="file"
                    class="form-control"
                    @change="handleFileChange"
                    accept="image/*"
                  >
                  <small class="text-muted">선택사항</small>
                </div>

                <div class="d-flex gap-2">
                  <button type="submit" class="btn btn-primary" :disabled="isSubmitting">
                    {{ isSubmitting ? '작성 중...' : '작성' }}
                  </button>
                  <button type="button" @click="$router.back()" class="btn btn-outline-secondary">
                    취소
                  </button>
                </div>
              </form>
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
import { useCommunityStore } from '@/stores/community'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const communityStore = useCommunityStore()
const authStore = useAuthStore()

const formData = ref({
  category: '',
  title: '',
  content: '',
  image: null
})

const isSubmitting = ref(false)

// 인증 확인
onMounted(() => {
  if (!authStore.isAuthenticated) {
    alert('로그인이 필요합니다.')
    router.push('/login')
  }
})

const handleFileChange = (event) => {
  const file = event.target.files[0]
  if (file) {
    formData.value.image = file
  }
}

const handleSubmit = async () => {
  if (isSubmitting.value) return

  // 유효성 검사
  if (!formData.value.category) {
    alert('카테고리를 선택해주세요.')
    return
  }
  if (!formData.value.title.trim()) {
    alert('제목을 입력해주세요.')
    return
  }
  if (!formData.value.content.trim()) {
    alert('내용을 입력해주세요.')
    return
  }

  try {
    isSubmitting.value = true

    const data = new FormData()
    data.append('category', formData.value.category)
    data.append('title', formData.value.title.trim())
    data.append('content', formData.value.content.trim())
    if (formData.value.image) {
      data.append('image', formData.value.image)
    }

    // API 연동
    await communityStore.createPost(data)

    alert('글이 작성되었습니다!')
    router.push('/community')
  } catch (error) {
    let errorMessage = '글 작성에 실패했습니다.'

    // 네트워크 에러
    if (!error.response) {
      errorMessage = '서버에 연결할 수 없습니다. 네트워크 연결을 확인해주세요.'
    }
    // 인증 에러
    else if (error.response.status === 401) {
      errorMessage = '로그인이 필요합니다.'
      setTimeout(() => router.push('/login'), 1500)
    }
    // 서버 에러
    else if (error.response.status >= 500) {
      errorMessage = '서버 오류가 발생했습니다. 잠시 후 다시 시도해주세요.'
    }
    // 유효성 검사 에러
    else if (error.response?.data) {
      const errors = error.response.data
      const errorMessages = []

      for (const [field, messages] of Object.entries(errors)) {
        if (Array.isArray(messages)) {
          errorMessages.push(...messages)
        } else if (typeof messages === 'string') {
          errorMessages.push(messages)
        }
      }

      if (errorMessages.length > 0) {
        errorMessage = errorMessages.join('\n')
      }
    }

    alert(errorMessage)
  } finally {
    isSubmitting.value = false
  }
}
</script>

<style scoped>
.community-create {
  padding: 2rem 0;
  min-height: 80vh;
}

.card {
  border: none;
  border-radius: 12px;
}

.card h3 {
  color: #333;
  font-weight: bold;
  margin-bottom: 1.5rem;
}

.form-label {
  font-weight: 600;
  color: #555;
  margin-bottom: 0.5rem;
}

.form-control,
.form-select {
  border-radius: 8px;
  border: 1px solid #ddd;
  padding: 0.75rem;
  transition: all 0.3s ease;
}

.form-control:focus,
.form-select:focus {
  border-color: var(--secondary);
  box-shadow: 0 0 0 0.2rem rgba(78, 205, 196, 0.25);
}

textarea.form-control {
  resize: vertical;
  min-height: 200px;
}

.btn {
  border-radius: 8px;
  padding: 0.625rem 1.5rem;
  font-weight: 600;
  transition: all 0.3s ease;
}

.btn:disabled {
  cursor: not-allowed;
  opacity: 0.6;
}

.d-flex.gap-2 {
  gap: 0.75rem;
}

/* 반응형 */
@media (max-width: 768px) {
  .community-create {
    padding: 1rem 0;
  }

  .card-body {
    padding: 1.5rem !important;
  }

  .d-flex.gap-2 {
    flex-direction: column;
  }

  .btn {
    width: 100%;
  }
}
</style>
