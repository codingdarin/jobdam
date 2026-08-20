<!-- views/SignUpView.vue -->
<template>
  <div class="signup">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-md-6">
          <div class="card shadow">
            <div class="card-body p-5">
              <h2 class="text-center mb-4">회원가입</h2>

              <form @submit.prevent="handleSubmit">
                <!-- 기본 정보 -->
                <div class="mb-3">
                  <label class="form-label">아이디</label>
                  <input type="text" class="form-control" v-model="formData.username" required>
                </div>

                <div class="mb-3">
                  <label class="form-label">이메일</label>
                  <input type="email" class="form-control" v-model="formData.email" required>
                </div>

                <div class="mb-3">
                  <label class="form-label">비밀번호</label>
                  <input type="password" class="form-control" v-model="formData.password" required>
                </div>

                <div class="mb-3">
                  <label class="form-label">비밀번호 확인</label>
                  <input type="password" class="form-control" v-model="formData.password2" required>
                </div>

                <!-- 프로필 정보 -->
                <hr class="my-4">
                <h5 class="mb-3">프로필 정보</h5>

                <div class="mb-3">
                  <label class="form-label">출생년도</label>
                  <input type="number" class="form-control" v-model.number="formData.birth_year" placeholder="예: 2000" required>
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
                  <label class="form-label">나의 상황 (선택)</label>
                  <div class="form-check">
                    <input type="checkbox" class="form-check-input" id="is_neet" v-model="formData.is_neet">
                    <label class="form-check-label" for="is_neet">현재 일도 학업도 하지 않고 있어요</label>
                  </div>
                  <div class="form-check">
                    <input type="checkbox" class="form-check-input" id="is_low_income" v-model="formData.is_low_income">
                    <label class="form-check-label" for="is_low_income">경제적으로 어려운 상황이에요</label>
                  </div>
                  <div class="form-check">
                    <input type="checkbox" class="form-check-input" id="is_disabled" v-model="formData.is_disabled">
                    <label class="form-check-label" for="is_disabled">장애가 있어요</label>
                  </div>
                  <div class="form-check">
                    <input type="checkbox" class="form-check-input" id="is_career_break" v-model="formData.is_career_break">
                    <label class="form-check-label" for="is_career_break">육아, 간병 등으로 일을 쉬고 있어요</label>
                  </div>
                </div>

                <!-- 관심 분야 -->
                <div class="mb-3">
                  <label class="form-label">관심 분야 (선택, 복수 선택 가능)</label>
                  <div class="row g-2">
                    <div class="col-6" v-for="interest in availableInterests" :key="interest">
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

                <button type="submit" class="btn btn-primary w-100 mt-3" :disabled="isSubmitting">
                  {{ isSubmitting ? '가입 중...' : '가입하기' }}
                </button>
              </form>

              <div class="text-center mt-3">
                <router-link to="/login">이미 계정이 있으신가요?</router-link>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()

const availableInterests = [
  'IT', '서비스', '제조', '교육', '의료',
  '금융', '디자인', '마케팅', '영업', '기타'
]

const formData = ref({
  username: '',
  email: '',
  password: '',
  password2: '',
  birth_year: '',
  region: '',
  education: 'none',
  is_neet: false,
  is_low_income: false,
  is_disabled: false,
  is_career_break: false,
  interests: [],
  bio: ''
})

const isSubmitting = ref(false)

const handleSubmit = async () => {
  if (isSubmitting.value) return

  try {
    isSubmitting.value = true
    await authStore.signup(formData.value)
  } catch (error) {
    // DRF 에러 응답 파싱
    let errorMessage = '회원가입에 실패했습니다.'

    if (error.response?.data) {
      const errors = error.response.data
      const errorMessages = []

      // 각 필드의 에러 메시지 수집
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
.signup {
  padding: 3rem 0;
}

.form-check {
  padding-left: 1.5rem;
}

.form-check-input {
  cursor: pointer;
}

.form-check-label {
  cursor: pointer;
}
</style>
