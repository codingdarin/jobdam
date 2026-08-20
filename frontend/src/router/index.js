import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    // 온보딩
    {
      path: '/onboarding',
      name: 'Onboarding',
      component: () => import('../views/OnboardingView.vue')
    },

    // 메인
    {
      path: '/',
      name: 'Home',
      component: HomeView
    },

    // 인증
    {
      path: '/signup',
      name: 'SignUp',
      component: () => import('../views/SignUpView.vue')
    },
    {
      path: '/login',
      name: 'Login',
      component: () => import('../views/LoginView.vue')
    },
    {
      path: '/auth/social/callback',
      name: 'SocialCallback',
      component: () => import('../views/SocialCallbackView.vue')
    },

    // 정책
    {
      path: '/policies',
      name: 'PolicyList',
      component: () => import('../views/PolicyListView.vue')
    },
    {
      path: '/policies/:id',
      name: 'PolicyDetail',
      component: () => import('../views/PolicyDetailView.vue')
    },

    // 채용공고
    {
      path: '/jobs',
      name: 'JobList',
      component: () => import('../views/JobListView.vue')
    },
    {
      path: '/pwd-jobs',
      name: 'PwdJobList',
      component: () => import('../views/JobListView.vue')
    },
    {
      path: '/senior-jobs',
      name: 'SeniorJobList',
      component: () => import('../views/JobListView.vue')
    },
    {
      path: '/jobs/:id',
      name: 'JobDetail',
      component: () => import('../views/JobDetailView.vue')
    },

    // 북마크
    {
      path: '/bookmarks',
      name: 'Bookmarks',
      component: () => import('../views/BookmarksView.vue'),
      meta: { requiresAuth: true }
    },

    // 추천
    {
      path: '/recommend',
      name: 'Recommend',
      component: () => import('../views/RecommendView.vue'),
      meta: { requiresAuth: true }
    },

    // 마이페이지
    {
      path: '/mypage',
      name: 'MyPage',
      component: () => import('../views/MyPageView.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/mypage/edit',
      name: 'ProfileEdit',
      component: () => import('../views/ProfileEditView.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/mypage/reviews',
      name: 'MyReviews',
      component: () => import('../views/MyReviewsView.vue'),
      meta: { requiresAuth: true }
    },

    // 커뮤니티 (순서 중요: create를 :id 보다 먼저 배치)
    {
      path: '/community',
      name: 'CommunityList',
      component: () => import('../views/CommunityListView.vue')
    },
    {
      path: '/community/create',
      name: 'CommunityCreate',
      component: () => import('../views/CommunityCreateView.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/community/:id',
      name: 'CommunityDetail',
      component: () => import('../views/CommunityDetailView.vue')
    },

    // 취업지원센터 찾기
    {
      path: '/job-centers',
      name: 'JobCenterMap',
      component: () => import('../views/JobCenterMapView.vue')
    },

    // 취업 축하
    {
      path: '/congratulation',
      name: 'Congratulation',
      component: () => import('../views/CongratulationView.vue'),
      meta: { requiresAuth: true }
    },

    // 404
    {
      path: '/:pathMatch(.*)*',
      name: 'NotFound',
      component: () => import('../views/NotFoundView.vue')
    }
  ]
})

// Navigation Guard
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  const onboardingCompleted = localStorage.getItem('onboarding_completed')

  // 온보딩 체크: 홈페이지 접속 시 온보딩이 완료되지 않았으면 온보딩으로 리다이렉트
  if (to.path === '/' && !onboardingCompleted && from.path !== '/onboarding') {
    next('/onboarding')
    return
  }

  // 인증 체크
  if (to.meta.requiresAuth && !token) {
    next('/login')
  } else {
    next()
  }
})

export default router
