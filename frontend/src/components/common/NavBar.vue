<!-- components/common/NavBar.vue -->
<template>
  <nav class="navbar navbar-expand-lg navbar-light fixed-top">
    <div class="container">
      <router-link to="/" class="navbar-brand">
        JobDam 🧱
      </router-link>

      <button
        class="navbar-toggler"
        type="button"
        data-bs-toggle="collapse"
        data-bs-target="#navbarNav"
      >
        <span class="navbar-toggler-icon"></span>
      </button>

      <div class="collapse navbar-collapse" id="navbarNav">
        <ul class="navbar-nav ms-auto">
          <!-- 정책 드롭다운 -->
          <li class="nav-item dropdown" @mouseenter="showDropdown" @mouseleave="hideDropdown">
            <router-link
              to="/policies"
              class="nav-link dropdown-toggle"
              :class="{ show: isPolicyDropdownOpen }"
              aria-expanded="false"
            >
              📋 취업 지원 정책
            </router-link>
            <ul class="dropdown-menu" :class="{ show: isPolicyDropdownOpen }">
              <li>
                <router-link to="/policies" class="dropdown-item">
                  전체 정책
                </router-link>
              </li>
              <li>
                <router-link to="/recommend" class="dropdown-item">
                  나를 위한 추천
                </router-link>
              </li>
              <li v-if="isAuthenticated">
                <router-link to="/bookmarks" class="dropdown-item">
                  북마크한 정책
                </router-link>
              </li>
            </ul>
          </li>

          <!-- 채용공고 드롭다운 -->
          <li class="nav-item dropdown" @mouseenter="showJobDropdown" @mouseleave="hideJobDropdown">
            <router-link
              to="/jobs"
              class="nav-link dropdown-toggle"
              :class="{ show: isJobDropdownOpen }"
              aria-expanded="false"
            >
              💼 채용공고
            </router-link>
            <ul class="dropdown-menu" :class="{ show: isJobDropdownOpen }">
              <li>
                <router-link to="/jobs" class="dropdown-item">
                  전체 채용공고
                </router-link>
              </li>
              <li>
                <router-link to="/pwd-jobs" class="dropdown-item">
                  장애인 채용공고
                </router-link>
              </li>
              <li>
                <router-link to="/senior-jobs" class="dropdown-item">
                  어르신 채용공고
                </router-link>
              </li>
            </ul>
          </li>

          <!-- 취업지원센터 -->
          <li class="nav-item">
            <router-link to="/job-centers" class="nav-link">🏢 취업지원센터</router-link>
          </li>

          <!-- 커뮤니티 -->
          <li class="nav-item">
            <router-link to="/community" class="nav-link">💬 커뮤니티</router-link>
          </li>

          <!-- 로그인 상태 -->
          <template v-if="isAuthenticated">
            <!-- 마이페이지 드롭다운 -->
            <li class="nav-item dropdown" @mouseenter="showMypageDropdown" @mouseleave="hideMypageDropdown">
              <router-link
                to="/mypage"
                class="nav-link dropdown-toggle"
                :class="{ show: isMypageDropdownOpen }"
                aria-expanded="false"
              >
                👤 마이페이지
              </router-link>
              <ul class="dropdown-menu dropdown-menu-end" :class="{ show: isMypageDropdownOpen }">
                <li>
                  <router-link to="/mypage" class="dropdown-item">
                    내 활동
                  </router-link>
                </li>
                <li>
                  <router-link to="/mypage/edit" class="dropdown-item">
                    프로필 수정
                  </router-link>
                </li>
                <li><hr class="dropdown-divider"></li>
                <li>
                  <a @click="handleLogout" class="dropdown-item text-danger" href="#" role="button">
                    로그아웃
                  </a>
                </li>
              </ul>
            </li>
          </template>

          <!-- 비로그인 상태 -->
          <template v-else>
            <li class="nav-item">
              <router-link to="/login" class="nav-link fw-bold text-primary">로그인</router-link>
            </li>
            <li class="nav-item">
              <router-link to="/signup" class="btn btn-primary btn-sm ms-2">
                회원가입
              </router-link>
            </li>
          </template>
        </ul>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()
const isAuthenticated = computed(() => authStore.isAuthenticated)

// 드롭다운 상태 관리
const isPolicyDropdownOpen = ref(false)
const isJobDropdownOpen = ref(false)
const isMypageDropdownOpen = ref(false)

// 정책 드롭다운
const showDropdown = () => {
  isPolicyDropdownOpen.value = true
}

const hideDropdown = () => {
  isPolicyDropdownOpen.value = false
}

// 채용공고 드롭다운
const showJobDropdown = () => {
  isJobDropdownOpen.value = true
}

const hideJobDropdown = () => {
  isJobDropdownOpen.value = false
}

// 마이페이지 드롭다운
const showMypageDropdown = () => {
  isMypageDropdownOpen.value = true
}

const hideMypageDropdown = () => {
  isMypageDropdownOpen.value = false
}

const handleLogout = (event) => {
  event.preventDefault()
  if (confirm('로그아웃 하시겠습니까?')) {
    authStore.logout()
  }
}
</script>

<style scoped>
.navbar {
  background: rgba(255, 255, 255, 0.95) !important;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
  padding: 0.8rem 0;
}

.navbar-brand {
  font-family: 'Cafe24SuperMagic', sans-serif;
  font-size: 1.5rem;
  color: var(--primary) !important;
  font-weight: 700;
}

.nav-link {
  margin: 0 0.5rem;
  font-weight: 500;
  transition: color 0.3s ease;
}

.nav-link:hover {
  color: var(--secondary) !important;
}

.nav-link.router-link-active {
  color: var(--secondary) !important;
  font-weight: 700;
}

.btn-primary {
  border-radius: 20px;
}

.btn-outline-secondary {
  border-radius: 20px;
}

/* 드롭다운 스타일 */
.dropdown-menu {
  border-radius: 12px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
  border: none;
  margin-top: 0;
  /* 상단에 패딩 추가해서 시각적 공간 확보하되 hover 영역은 유지 */
  padding: 0.75rem 0 0.5rem 0;
  /* 드롭다운과 트리거 사이 간격 없애기 */
  top: 100%;
}

/* 드롭다운 호버 영역 확장 */
.nav-item.dropdown {
  position: relative;
}

.dropdown-item {
  padding: 0.6rem 1.5rem;
  transition: all 0.3s ease;
  font-weight: 500;
}

.dropdown-item:hover {
  background-color: rgba(78, 205, 196, 0.1);
  color: var(--secondary);
  transform: translateX(5px);
}

.dropdown-item:active {
  background-color: var(--secondary);
  color: white;
}

.dropdown-divider {
  margin: 0.5rem 0;
}

.dropdown-toggle::after {
  margin-left: 0.3rem;
}

/* 드롭다운 활성 상태 */
.nav-item.dropdown .nav-link.show,
.nav-item.dropdown:hover .nav-link {
  color: var(--secondary) !important;
}

@media (max-width: 991px) {
  .nav-item {
    margin: 0.5rem 0;
  }

  .dropdown-menu {
    border: 1px solid #e0e0e0;
  }
}
</style>