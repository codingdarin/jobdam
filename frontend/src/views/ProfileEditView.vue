<!-- views/ProfileEditView.vue -->
<template>
  <div class="profile-edit">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-md-8">
          <div class="card shadow">
            <div class="card-body p-5">
              <div class="d-flex justify-content-between align-items-center mb-4">
                <h2>프로필 수정</h2>
                <button @click="$router.back()" class="btn btn-outline-secondary">
                  ← 뒤로
                </button>
              </div>

              <div v-if="loading" class="text-center py-5">
                <div class="spinner-border text-primary" role="status">
                  <span class="visually-hidden">로딩 중...</span>
                </div>
              </div>

              <form v-else @submit.prevent="handleSubmit">
                <!-- 읽기 전용 정보 -->
                <div class="mb-4">
                  <h5 class="mb-3">기본 정보</h5>
                  <div class="row">
                    <div class="col-md-6 mb-3">
                      <label class="form-label">아이디</label>
                      <input type="text" class="form-control" :value="formData.username" disabled>
                      <small class="text-muted">아이디는 변경할 수 없습니다</small>
                    </div>
                    <div class="col-md-6 mb-3">
                      <label class="form-label">이메일</label>
                      <input type="email" class="form-control" :value="formData.email" disabled>
                      <small class="text-muted">이메일은 변경할 수 없습니다</small>
                    </div>
                  </div>
                </div>

                <hr class="my-4">

                <!-- 수정 가능한 프로필 정보 -->
                <h5 class="mb-3">프로필 정보</h5>

                <div class="mb-3">
                  <label class="form-label">출생년도</label>
                  <input
                    type="number"
                    class="form-control"
                    v-model.number="formData.birth_year"
                    placeholder="예: 2000"
                    required
                    min="1900"
                    :max="new Date().getFullYear()"
                  >
                </div>

                <div class="mb-3">
                  <label class="form-label">지역</label>
                  <select class="form-select" v-model="formData.region" required>
                    <option value="">지역 선택</option>
                    <option value="서울">서울</option>
                    <option value="경기">경기</option>
                    <option value="인천">인천</option>
                    <option value="부산">부산</option>
                    <option value="대구">대구</option>
                    <option value="광주">광주</option>
                    <option value="대전">대전</option>
                    <option value="울산">울산</option>
                    <option value="세종">세종</option>
                    <option value="강원">강원</option>
                    <option value="충북">충북</option>
                    <option value="충남">충남</option>
                    <option value="전북">전북</option>
                    <option value="전남">전남</option>
                    <option value="경북">경북</option>
                    <option value="경남">경남</option>
                    <option value="제주">제주</option>
                  </select>
                </div>

                <div class="mb-3">
                  <label class="form-label">학력</label>
                  <select class="form-select" v-model="formData.education" required>
                    <option value="none">학력무관</option>
                    <option value="high">고졸</option>
                    <option value="college">대졸(2-3년)</option>
                    <option value="university">대졸(4년)</option>
                  </select>
                </div>

                <!-- 해당 사항 체크 -->
                <div class="mb-3">
                  <label class="form-label">해당 사항 (선택)</label>
                  <div class="form-check">
                    <input type="checkbox" class="form-check-input" id="is_neet" v-model="formData.is_neet">
                    <label class="form-check-label" for="is_neet">니트족</label>
                  </div>
                  <div class="form-check">
                    <input type="checkbox" class="form-check-input" id="is_low_income" v-model="formData.is_low_income">
                    <label class="form-check-label" for="is_low_income">저소득층</label>
                  </div>
                  <div class="form-check">
                    <input type="checkbox" class="form-check-input" id="is_disabled" v-model="formData.is_disabled">
                    <label class="form-check-label" for="is_disabled">장애인</label>
                  </div>
                  <div class="form-check">
                    <input type="checkbox" class="form-check-input" id="is_career_break" v-model="formData.is_career_break">
                    <label class="form-check-label" for="is_career_break">경력단절</label>
                  </div>
                </div>

                <!-- 관심 분야 -->
                <div class="mb-4">
                  <label class="form-label">관심 분야 (선택, 복수 선택 가능)</label>
                  <div class="row g-2">
                    <div class="col-6 col-md-4" v-for="interest in interestOptions" :key="interest">
                      <div class="form-check">
                        <input
                          type="checkbox"
                          class="form-check-input"
                          :id="`interest-${interest}`"
                          :value="interest"
                          v-model="formData.interests"
                        >
                        <label class="form-check-label" :for="`interest-${interest}`">
                          {{ interest }}
                        </label>
                      </div>
                    </div>
                  </div>
                </div>

                <!-- 자기소개 -->
                <div class="mb-4">
                  <label class="form-label">자기소개 (선택)</label>
                  <textarea
                    v-model="formData.bio"
                    class="form-control"
                    rows="4"
                    maxlength="500"
                    placeholder="예: 대학 졸업 후 취업 준비 중입니다. 프로그래밍 국비 교육을 받고 싶습니다."
                  ></textarea>
                  <small class="text-muted">
                    <i class="bi bi-robot"></i> AI가 당신의 상황을 더 잘 이해하고 맞춤형 정책을 추천하는데 활용됩니다 (최대 500자)
                  </small>
                </div>

                <!-- 에러 메시지 -->
                <div v-if="error" class="alert alert-danger">
                  {{ error }}
                </div>

                <!-- 제출 버튼 -->
                <div class="d-grid gap-2">
                  <button type="submit" class="btn btn-primary btn-lg" :disabled="submitting">
                    <span v-if="submitting">
                      <span class="spinner-border spinner-border-sm me-2"></span>
                      저장 중...
                    </span>
                    <span v-else>저장하기</span>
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
import { useAuthStore } from '@/stores/auth'
import api from '@/api'

const router = useRouter()
const authStore = useAuthStore()

const loading = ref(true)
const submitting = ref(false)
const error = ref('')

const formData = ref({
  username: '',
  email: '',
  birth_year: null,
  region: '',
  education: 'none',
  is_neet: false,
  is_disabled: false,
  is_low_income: false,
  is_career_break: false,
  interests: []
})

const interestOptions = [
  'IT/개발', '디자인', '마케팅', '영업',
  '서비스', '제조', '교육', '의료',
  '금융', '건설', '유통', '기타'
]

// 프로필 불러오기
const loadProfile = async () => {
  try {
    const response = await api.get('/accounts/profile/')
    const profile = response.data

    formData.value = {
      username: profile.username || '',
      email: profile.email || '',
      birth_year: profile.birth_year || null,
      region: profile.region || '',
      education: profile.education || 'none',
      is_neet: profile.is_neet || false,
      is_disabled: profile.is_disabled || false,
      is_low_income: profile.is_low_income || false,
      is_career_break: profile.is_career_break || false,
      interests: Array.isArray(profile.interests) ? profile.interests : [],
      bio: profile.bio || ''
    }
  } catch (err) {
    error.value = '프로필을 불러오는데 실패했습니다.'
  } finally {
    loading.value = false
  }
}

// 프로필 수정 제출
const handleSubmit = async () => {
  submitting.value = true
  error.value = ''

  try {
    // 수정 가능한 필드만 전송
    const updateData = {
      birth_year: formData.value.birth_year,
      region: formData.value.region,
      education: formData.value.education,
      is_neet: formData.value.is_neet,
      is_disabled: formData.value.is_disabled,
      is_low_income: formData.value.is_low_income,
      is_career_break: formData.value.is_career_break,
      interests: formData.value.interests,
      bio: formData.value.bio
    }

    await api.patch('/accounts/profile/', updateData)
    alert('프로필이 수정되었습니다! 경험치 +5')
    router.push('/mypage')
  } catch (err) {
    if (err.response?.data) {
      const errors = err.response.data
      if (typeof errors === 'object') {
        error.value = Object.entries(errors)
          .map(([key, value]) => `${key}: ${Array.isArray(value) ? value.join(', ') : value}`)
          .join(' / ')
      } else {
        error.value = String(errors)
      }
    } else {
      error.value = '프로필 수정에 실패했습니다.'
    }
  } finally {
    submitting.value = false
  }
}

onMounted(() => {
  if (!authStore.isAuthenticated) {
    alert('로그인이 필요합니다.')
    router.push('/login')
    return
  }
  loadProfile()
})
</script>

<style scoped>
.profile-edit {
  padding: 2rem 0;
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.card {
  border: none;
  border-radius: 15px;
}

.form-label {
  font-weight: 600;
  color: #555;
}

.form-control:focus,
.form-select:focus,
.form-check-input:focus {
  border-color: var(--secondary);
  box-shadow: 0 0 0 0.2rem rgba(78, 205, 196, 0.25);
}

.form-control:disabled {
  background-color: #f8f9fa;
  cursor: not-allowed;
}
</style>
