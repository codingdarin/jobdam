<!-- views/LoginView.vue -->
<template>
  <div class="login">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-md-5">
          <div class="card shadow">
            <div class="card-body p-5">
              <h2 class="text-center mb-4">로그인</h2>
              
              <form @submit.prevent="handleSubmit">
                <div class="mb-3">
                  <label class="form-label">아이디</label>
                  <input 
                    type="text" 
                    class="form-control" 
                    v-model="formData.username" 
                    required
                  >
                </div>
                
                <div class="mb-3">
                  <label class="form-label">비밀번호</label>
                  <input 
                    type="password" 
                    class="form-control" 
                    v-model="formData.password" 
                    required
                  >
                </div>

                <button type="submit" class="btn btn-primary w-100 mt-3">
                  로그인
                </button>
              </form>

              <div class="text-center mt-3">
                <router-link to="/signup">회원가입</router-link>
              </div>

              <!-- 소셜 로그인 구분선 -->
              <div class="divider my-4">
                <span>또는</span>
              </div>

              <!-- 소셜 로그인 버튼 -->
              <div class="social-login">
                <button
                  type="button"
                  class="btn btn-kakao w-100 mb-2"
                  @click="handleKakaoLogin"
                >
                  <i class="bi bi-chat-fill me-2"></i>
                  카카오로 로그인
                </button>

                <button
                  type="button"
                  class="btn btn-google w-100"
                  @click="handleGoogleLogin"
                >
                  <i class="bi bi-google me-2"></i>
                  구글로 로그인
                </button>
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
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const formData = ref({
  username: '',
  password: ''
})

const handleSubmit = async () => {
  try {
    await authStore.login(formData.value)
  } catch (error) {
    alert('로그인 실패: ' + error.response?.data?.message)
  }
}

// 카카오 소셜 로그인
const handleKakaoLogin = () => {
  window.location.href = `${API_URL}/accounts/kakao/login/`
}

// 구글 소셜 로그인
const handleGoogleLogin = () => {
  window.location.href = `${API_URL}/accounts/google/login/`
}
</script>

<style scoped>
.login {
  padding: 5rem 0;
}

/* 구분선 스타일 */
.divider {
  position: relative;
  text-align: center;
  margin: 1.5rem 0;
}

.divider::before {
  content: '';
  position: absolute;
  top: 50%;
  left: 0;
  width: 100%;
  height: 1px;
  background-color: #dee2e6;
}

.divider span {
  position: relative;
  background-color: white;
  padding: 0 1rem;
  color: #6c757d;
  font-size: 0.875rem;
}

/* 카카오 로그인 버튼 */
.btn-kakao {
  background-color: #FEE500;
  color: #000000;
  border: none;
  font-weight: 600;
  padding: 0.75rem;
  transition: all 0.2s;
}

.btn-kakao:hover {
  background-color: #FDD835;
  color: #000000;
  transform: translateY(-1px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

/* 구글 로그인 버튼 */
.btn-google {
  background-color: #ffffff;
  color: #757575;
  border: 1px solid #dadce0;
  font-weight: 600;
  padding: 0.75rem;
  transition: all 0.2s;
}

.btn-google:hover {
  background-color: #f8f9fa;
  color: #757575;
  transform: translateY(-1px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}
</style>