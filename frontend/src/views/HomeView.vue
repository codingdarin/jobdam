<!-- views/HomeView.vue -->
<template>
  <div class="home">
    <!-- Hero Section - 벽 -->
    <section class="hero-section">
      <div class="hero-content">
        <!-- 압정 장식 -->
        <img src="@/assets/압정.png" class="hero-pushpin" alt="압정">

        <h1 class="hero-title">취업의 벽, 함께 넘어요</h1>
        <p class="hero-subtitle">흩어진 정책 정보를 한 곳에, 경험을 공유하는 커뮤니티</p>
        <button class="hero-cta" @click="scrollToService">시작하기</button>
      </div>
      <div class="scroll-indicator">
        <svg width="30" height="50" viewBox="0 0 30 50">
          <rect x="10" y="10" width="10" height="30" rx="5" fill="none" stroke="white" stroke-width="2"/>
          <circle cx="15" cy="20" r="2" fill="white"/>
        </svg>
      </div>
    </section>

    <!-- Service Section -->
    <section class="service-section">
      <div class="container">
        <h2 class="section-title text-black mb-5">JobDam이 제공하는 서비스</h2>
        <div class="service-cards">
          <div class="service-card">
            <div class="service-icon">📋</div>
            <h3 class="service-title">정책 정보 통합</h3>
            <p class="service-desc">Work-net, 고용24, HRD-Net 등 <br>흩어진 정부 지원 정책을 한눈에</p>
            <router-link to="/policies" class="btn btn-primary mt-3">정책 찾기</router-link>
          </div>
          <div class="service-card">
            <div class="service-icon">🔍</div>
            <h3 class="service-title">맞춤 채용 공고</h3>
            <p class="service-desc">실시간 API 기반, 모두를 위한 채용 정보부터 
              <br>나만의 AI 맞춤 추천까지</p>
            <router-link to="/recommend" class="btn btn-primary mt-3">추천 받기</router-link>
          </div>
          <div class="service-card">
            <div class="service-icon">💬</div>
            <h3 class="service-title">경험 공유 커뮤니티</h3>
            <p class="service-desc">취업 팁, 질문, 성공 후기를 <br>전단지처럼 자유롭게 공유</p>
            <router-link to="/community" class="btn btn-primary mt-3">커뮤니티</router-link>
          </div>
        </div>
      </div>
    </section>

    <!-- 최근 커뮤니티 미리보기 -->
    <section class="recent-community-section">
      <div class="container">
        <h2 class="section-title-dark mb-5">💬 최근 커뮤니티 소식</h2>
        <div class="row">
          <div class="col-md-4 mb-4" v-for="post in recentPosts" :key="post.id">
            <router-link :to="`/community/${post.id}`" class="text-decoration-none">
              <div class="preview-card">
                <span v-if="post.category === 'success'" class="category-badge success-story">성공후기</span>
                <span v-else-if="post.category === 'question'" class="category-badge question">질문</span>
                <span v-else class="category-badge tip">정보공유</span>
                <h5 class="preview-title">{{ post.title }}</h5>
                <p class="preview-meta">{{ post.user?.username }} | {{ post.created_at }}</p>
              </div>
            </router-link>
          </div>
        </div>
        <div class="text-center mt-4">
          <router-link to="/community" class="btn btn-outline-primary btn-lg">
            더 많은 게시글 보기
          </router-link>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { useCommunityStore } from '@/stores/community'

const communityStore = useCommunityStore()

const recentPosts = computed(() => communityStore.posts.slice(0, 6))

const scrollToService = () => {
  window.scrollTo({
    top: document.querySelector('.service-section').offsetTop - 80,
    behavior: 'smooth'
  })
}

onMounted(async () => {
  await communityStore.fetchPosts()
})
</script>

<style scoped>
.home {
  margin-top: -65px; /* 네비게이션 바 높이만큼 */
}

/* Hero Section - 벽 */
.hero-section {
  height: 100vh;
  background:
    linear-gradient(rgba(255, 182, 120, 0.2), rgba(0,0,0,0.3)),
    url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300"><defs><pattern id="brick" x="0" y="0" width="120" height="60" patternUnits="userSpaceOnUse"><rect x="2" y="2" width="54" height="26" rx="3" ry="3" fill="%23CD853F" stroke="%23000000" stroke-width="2.5"/><rect x="62" y="2" width="54" height="26" rx="3" ry="3" fill="%23CD853F" stroke="%23000000" stroke-width="2.5"/><rect x="-27" y="32" width="54" height="26" rx="3" ry="3" fill="%23D2691E" stroke="%23000000" stroke-width="2.5"/><rect x="33" y="32" width="54" height="26" rx="3" ry="3" fill="%23D2691E" stroke="%23000000" stroke-width="2.5"/><rect x="93" y="32" width="54" height="26" rx="3" ry="3" fill="%23D2691E" stroke="%23000000" stroke-width="2.5"/></pattern></defs><rect fill="%23ffffff" width="400" height="300"/><rect fill="url(%23brick)" width="400" height="300"/></svg>');
  background-size: cover;
  background-position: center;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  color: white;
  position: relative;
}

.hero-content {
  text-align: center;
  z-index: 2;
  animation: fadeInUp 1s ease;
  background: white;
  border: 5px solid #333;
  box-shadow:
    5px 5px 0px #333,
    8px 8px 20px rgba(0, 0, 0, 0.2);
  border-radius: 7px;
  padding: 60px 80px;
  position: relative;
  max-width: 800px;
}

/* 압정 장식 */
.hero-pushpin {
  position: absolute;
  top: 15px;
  left: 50%;
  transform: translateX(-50%);
  width: 35px;
  height: 35px;
  z-index: 1;
  pointer-events: none;
}

.hero-title {
  font-size: 4rem;
  margin-bottom: 1rem;
  color: #333;
}

.hero-subtitle {
  font-size: 1.5rem;
  margin-bottom: 2rem;
  color: #555;
}

.hero-cta {
  padding: 1rem 3rem;
  font-size: 1.2rem;
  background:
    linear-gradient(to right, #e74c3c 0px, #e74c3c 3px, transparent 3px, transparent 35px),
    #fef9e7;
  border: 2.5px solid #333;
  border-radius: 8px;
  color: #333;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.2s ease;
  box-shadow: 3px 3px 0px #333;
}

.hero-cta:hover {
  transform: translate(-2px, -2px);
  box-shadow: 5px 5px 0px #333;
  background:
    linear-gradient(to right, #e74c3c 0px, #e74c3c 3px, transparent 3px, transparent 35px),
    #fff9db;
}

.scroll-indicator {
  position: absolute;
  bottom: 30px;
  animation: bounce 2s infinite;
}

/* Service Section */
.service-section {
  padding: 80px 0;
  background:
    linear-gradient(to right, #e74c3c 0px, #e74c3c 3px, transparent 3px, transparent 60px),
    repeating-linear-gradient(
      transparent,
      transparent 29px,
      #a8d5e2 29px,
      #a8d5e2 30px
    ),
    #fef9e7;
  border-top: 4px solid #333;
  border-bottom: 4px solid #333;
}

.section-title {
  text-align: center;
  font-size: 2.5rem;
  text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
}

.service-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 30px;
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.service-card {
  background: white;
  padding: 40px 30px;
  border-radius: 15px;
  text-align: center;
  transition: all 0.3s ease;
  border: 2.5px solid #333;
  box-shadow:
    5px 5px 0px #333,
    8px 8px 20px rgba(0, 0, 0, 0.2);
}

.service-card:hover {
  transform: translate(-2px, -8px);
  box-shadow:
    7px 7px 0px #333,
    10px 10px 25px rgba(0, 0, 0, 0.3);
}

.service-icon {
  font-size: 3rem;
  margin-bottom: 20px;
}

.service-title {
  font-size: 1.5rem;
  margin-bottom: 15px;
  color: #333;
}

.service-desc {
  color: #666;
  line-height: 1.6;
}

/* 노트패드 느낌의 버튼 스타일 */
.service-card .btn-primary {
  background:
    linear-gradient(to right, #e74c3c 0px, #e74c3c 3px, transparent 3px, transparent 35px),
    #fef9e7;
  border: 2.5px solid #333;
  color: #333;
  font-weight: 600;
  padding: 12px 24px;
  box-shadow: 3px 3px 0px #333;
  transition: all 0.2s ease;
  text-decoration: none;
  display: inline-block;
}

.service-card .btn-primary:hover {
  transform: translate(-2px, -2px);
  box-shadow: 5px 5px 0px #333;
  background:
    linear-gradient(to right, #e74c3c 0px, #e74c3c 3px, transparent 3px, transparent 35px),
    #fff9db;
}

/* Recent Community Section */
.recent-community-section {
  padding: 80px 0;
  background: #f8f9fa;
  border-bottom: 4px solid #333;
}

.section-title-dark {
  text-align: center;
  font-size: 2.5rem;
  color: #333;
}

.preview-card {
  background: white;
  padding: 25px;
  border-radius: 12px;
  transition: all 0.3s ease;
  height: 100%;
  position: relative;
  border: 2.5px solid #333;
  box-shadow:
    4px 4px 0px #333,
    6px 6px 15px rgba(0, 0, 0, 0.15);
}

.preview-card:hover {
  transform: translate(-2px, -5px);
  box-shadow:
    6px 6px 0px #333,
    8px 8px 20px rgba(0, 0, 0, 0.2);
}

.category-badge {
  display: inline-block;
  padding: 5px 12px;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: bold;
  margin-bottom: 15px;
}

.category-badge.tip {
  background: var(--tip);
  color: #333;
}

.category-badge.question {
  background: var(--question);
  color: #333;
}

.category-badge.success-story {
  background: var(--success-story);
  color: #333;
}

.preview-title {
  color: #333;
  font-size: 1.2rem;
  margin-bottom: 10px;
  font-weight: bold;
}

.preview-meta {
  color: #666;
  font-size: 0.9rem;
  margin: 0;
}

/* 더 많은 게시글 보기 버튼 */
.recent-community-section .btn-outline-primary {
  background:
    linear-gradient(to right, #e74c3c 0px, #e74c3c 3px, transparent 3px, transparent 35px),
    #fef9e7;
  border: 2.5px solid #333;
  color: #333;
  font-weight: 600;
  box-shadow: 3px 3px 0px #333;
  transition: all 0.2s ease;
}

.recent-community-section .btn-outline-primary:hover {
  transform: translate(-2px, -2px);
  box-shadow: 5px 5px 0px #333;
  background:
    linear-gradient(to right, #e74c3c 0px, #e74c3c 3px, transparent 3px, transparent 35px),
    #fff9db;
  border: 2.5px solid #333;
  color: #333;
}

/* Responsive */
@media (max-width: 768px) {
  .hero-title {
    font-size: 2.5rem;
  }

  .hero-subtitle {
    font-size: 1.2rem;
  }
}
</style>