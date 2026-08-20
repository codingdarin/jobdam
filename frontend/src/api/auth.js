import api from './index'

export default {
  // 회원가입
  signup(userData) {
    return api.post('/accounts/signup/', userData)
  },

  // 로그인
  login(credentials) {
    return api.post('/accounts/login/', credentials)
  },

  // 로그아웃
  logout() {
    return api.post('/accounts/logout/')
  },

  // 프로필 조회
  getProfile() {
    return api.get('/accounts/profile/')
  },

  // 프로필 수정
  updateProfile(profileData) {
    return api.put('/accounts/profile/', profileData)
  },

  // 온보딩 완료
  completeOnboarding() {
    return api.patch('/accounts/onboarding/')
  },

  // 회원 탈퇴
  deleteAccount(password = null) {
    return api.delete('/accounts/delete/', {
      data: password ? { password } : {}
    })
  },

  // 취업 성공 정보 업데이트
  updateEmployment() {
    return api.post('/accounts/employment/')
  }
}