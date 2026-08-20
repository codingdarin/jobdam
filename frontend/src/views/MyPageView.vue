<!-- views/MyPageView.vue -->
<template>
  <div class="mypage">
    <div class="container">
      <!-- 로딩 상태 -->
      <div v-if="loading" class="text-center py-5">
        <div class="spinner-border text-primary" role="status">
          <span class="visually-hidden">로딩 중...</span>
        </div>
        <p class="mt-3">마이페이지를 불러오는 중입니다...</p>
      </div>

      <!-- 에러 상태 -->
      <div v-else-if="error" class="alert alert-danger" role="alert">
        <h4 class="alert-heading">⚠️ 오류가 발생했습니다</h4>
        <p>{{ error }}</p>
        <button @click="loadData" class="btn btn-outline-danger">다시 시도</button>
      </div>

      <!-- 정상 상태 -->
      <div v-else>
        <h2 class="mb-4">{{ displayName }} 님의 마이페이지</h2>

        <div class="row">
          <!-- 망치 상태 -->
          <div class="col-md-4 mb-4">
            <HammerStatus :user="user" />

            <!-- 취업 성공 등록 카드 -->
            <div v-if="!user?.is_employed" class="card shadow border-success mt-4">
              <div class="card-body p-4 text-center">
                <h5 class="card-title text-success mb-3">🎉 취업에 성공하셨나요?</h5>
                <p class="text-muted small mb-3">
                  취업 성공을 등록하고<br>
                  벽을 부순 경험을 공유하세요!
                </p>
                <router-link to="/congratulation" class="btn btn-success w-100">
                  취업 성공 등록
                </router-link>
              </div>
            </div>

            <!-- 취업 성공 완료 상태 -->
            <div v-else class="card shadow border-warning mt-4">
              <div class="card-body p-4 text-center bg-light">
                <h5 class="card-title text-warning mb-3">🏆 벽을 부수셨네요!</h5>
                <p class="text-muted small mb-0">
                  축하드립니다!<br>
                  취업 성공을 달성하셨습니다.
                </p>
              </div>
            </div>
          </div>

          <!-- 내 활동 -->
          <div class="col-md-8 mb-4">
            <div class="card shadow">
              <div class="card-body p-4">
                <h4 class="mb-3">📌 내 활동</h4>

                <div class="list-group mb-4">
                  <router-link
                    to="/bookmarks"
                    class="list-group-item list-group-item-action"
                  >
                    📑 북마크 ({{ totalBookmarks }})
                  </router-link>
                  <router-link
                    to="/mypage/reviews"
                    class="list-group-item list-group-item-action"
                  >
                    ✍️ 작성한 후기 ({{ reviews.length }})
                  </router-link>
                  <router-link
                    to="/community?my=true"
                    class="list-group-item list-group-item-action"
                  >
                    💬 커뮤니티 글 ({{ myPostsCount }})
                  </router-link>
                </div>

                <!-- 배지 목록 -->
                <BadgeList :badges="user?.badges || []" :userStats="userStats" />

                <div class="mt-4">
                  <router-link to="/mypage/edit" class="btn btn-outline-primary me-2">
                    프로필 수정
                  </router-link>
                  <button @click="handleLogout" class="btn btn-outline-danger me-2">로그아웃</button>
                  <button @click="showDeleteModal = true" class="btn btn-outline-secondary">
                    회원 탈퇴
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 회원 탈퇴 확인 모달 -->
      <div v-if="showDeleteModal" class="modal-backdrop" @click.self="showDeleteModal = false">
        <div class="modal-dialog modal-dialog-centered">
          <div class="modal-content">
            <div class="modal-header">
              <h5 class="modal-title">⚠️ 회원 탈퇴</h5>
              <button type="button" class="btn-close" @click="showDeleteModal = false"></button>
            </div>
            <div class="modal-body">
              <p class="text-danger fw-bold">정말로 회원 탈퇴하시겠습니까?</p>
              <p class="text-muted small">
                탈퇴 시 모든 데이터가 삭제되며, 복구할 수 없습니다.<br>
                - 작성한 게시글, 댓글<br>
                - 북마크 및 후기<br>
                - 경험치 및 레벨 정보
              </p>

              <!-- 일반 회원가입 사용자는 비밀번호 확인 -->
              <div v-if="user?.has_usable_password" class="mb-3">
                <label class="form-label">비밀번호 확인</label>
                <input
                  type="password"
                  class="form-control"
                  v-model="deletePassword"
                  placeholder="비밀번호를 입력하세요"
                >
              </div>
            </div>
            <div class="modal-footer">
              <button type="button" class="btn btn-secondary" @click="showDeleteModal = false">
                취소
              </button>
              <button
                type="button"
                class="btn btn-danger"
                @click="handleDeleteAccount"
                :disabled="deletingAccount"
              >
                {{ deletingAccount ? '탈퇴 처리 중...' : '탈퇴하기' }}
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { usePolicyStore } from '@/stores/policy'
import { useJobStore } from '@/stores/job'
import { useCommunityStore } from '@/stores/community'
import HammerStatus from '@/components/mypage/HammerStatus.vue'
import BadgeList from '@/components/mypage/BadgeList.vue'
import policyAPI from '@/api/policy'
import communityAPI from '@/api/community'

const authStore = useAuthStore()
const policyStore = usePolicyStore()
const jobStore = useJobStore()
const communityStore = useCommunityStore()

const loading = ref(true)
const error = ref(null)

// 회원 탈퇴 관련
const showDeleteModal = ref(false)
const deletePassword = ref('')
const deletingAccount = ref(false)

const user = computed(() => authStore.user)
const policyBookmarks = computed(() => policyStore.bookmarks)
const jobBookmarks = computed(() => jobStore.bookmarks)
const totalBookmarks = computed(() => policyBookmarks.value.length + jobBookmarks.value.length)

// 사용자 이름 안전하게 표시
const displayName = computed(() => {
  if (!user.value) return '사용자'
  return user.value.username || user.value.name || '사용자'
})

// 내가 작성한 후기
const reviews = ref([])

// 내가 작성한 게시글 개수
const myPostsCount = ref(0)

const userStats = computed(() => ({
  postsCount: myPostsCount.value,
  reviewsCount: reviews.value.length,
  bookmarksCount: totalBookmarks.value,
  commentsCount: 0
}))

const handleLogout = () => {
  if (confirm('로그아웃 하시겠습니까?')) {
    authStore.logout()
  }
}

const handleDeleteAccount = async () => {
  try {
    deletingAccount.value = true

    // 비밀번호가 필요한 경우 (일반 회원가입 사용자)
    const password = user.value?.has_usable_password ? deletePassword.value : null

    await authStore.deleteAccount(password)
    alert('회원 탈퇴가 완료되었습니다.')
  } catch (error) {
    alert(error.response?.data?.error || '회원 탈퇴 중 오류가 발생했습니다.')
  } finally {
    deletingAccount.value = false
    showDeleteModal.value = false
    deletePassword.value = ''
  }
}

const loadData = async () => {
  loading.value = true
  error.value = null

  try {
    // 프로필과 데이터를 병렬로 불러오기
    const [profileData, policyBookmarksData, jobBookmarksData, reviewsData, myPostsData] = await Promise.all([
      authStore.fetchProfile(),
      policyStore.fetchBookmarks(),
      jobStore.fetchBookmarks(),
      policyAPI.getMyReviews(),
      communityAPI.getPosts({ my: 'true', page: 1 })
    ])

    // 후기 데이터 저장
    if (reviewsData?.data?.results) {
      reviews.value = reviewsData.data.results
    }

    // 내 게시글 개수 저장
    if (myPostsData?.data?.count !== undefined) {
      myPostsCount.value = myPostsData.data.count
    }
  } catch (err) {
    error.value = '마이페이지 데이터를 불러오는데 실패했습니다. 다시 시도해주세요.'
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadData()
})
</script>

<style scoped>
.mypage {
  padding: 2rem 0;
  min-height: 80vh;
}

.mypage h2 {
  color: #333;
  font-weight: bold;
  text-align: center;
  margin-bottom: 2.5rem;
}

.card {
  border-radius: 12px;
  transition: transform 0.3s ease;
  overflow: hidden;
}

.card:hover {
  transform: translate(-2px, -5px);
  box-shadow: 7px 7px 0px #333;
}

/* 취업 성공 등록 카드만 부드러운 스타일 유지 */
.card.border-success {
  border: 1px solid #28a745 !important;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1) !important;
}

.card.border-success:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 12px rgba(0, 0, 0, 0.15) !important;
}

/* 모달 스타일 */
.modal-backdrop {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1050;
}

.modal-dialog {
  max-width: 500px;
  width: 90%;
}

.modal-content {
  background: white;
  border-radius: 20px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
  overflow: hidden;
}

.modal-header {
  background: white;
  border-bottom: 1px solid #dee2e6;
  padding: 1.5rem 2rem;
}

.modal-title {
  margin: 0;
  font-weight: 600;
}

.modal-body {
  background: white;
  padding: 2rem;
}

.modal-footer {
  background: white;
  border-top: 1px solid #dee2e6;
  padding: 1.25rem 2rem;
}

.list-group-item {
  border: 2.5px solid #333 !important;
  border-radius: 8px !important;
  margin-bottom: 10px;
  transition: all 0.3s ease;
  box-shadow: 3px 3px 0px #333;
}

.list-group-item:hover {
  background-color: #f8f9fa;
  transform: translate(-2px, -2px);
  box-shadow: 5px 5px 0px #333;
}

.btn {
  border-radius: 8px;
  padding: 0.5rem 1.5rem;
  font-weight: 600;
  transition: all 0.2s ease;
}

/* 버튼 스타일 통일 */
.mypage .btn-outline-primary {
  background: white !important;
  border: 2.5px solid #4ECDC4 !important;
  color: #4ECDC4 !important;
  box-shadow: 3px 3px 0px #333 !important;
}

.mypage .btn-outline-primary:hover {
  background: #4ECDC4 !important;
  color: white !important;
  transform: translate(-2px, -2px);
  box-shadow: 5px 5px 0px #333 !important;
}

.mypage .btn-outline-danger {
  background: white;
  border: 2.5px solid #dc3545 !important;
  color: #dc3545;
  box-shadow: 3px 3px 0px #333;
}

.mypage .btn-outline-danger:hover {
  background: #dc3545;
  color: white;
  transform: translate(-2px, -2px);
  box-shadow: 5px 5px 0px #333;
}

.mypage .btn-outline-secondary {
  background: white;
  border: 2.5px solid #6c757d !important;
  color: #6c757d;
  box-shadow: 3px 3px 0px #333;
}

.mypage .btn-outline-secondary:hover {
  background: #6c757d;
  color: white;
  transform: translate(-2px, -2px);
  box-shadow: 5px 5px 0px #333;
}

.spinner-border {
  width: 3rem;
  height: 3rem;
}

.alert {
  border-radius: 12px;
  border: none;
}

/* 반응형 디자인 */
@media (max-width: 768px) {
  .mypage {
    padding: 1rem 0;
  }

  .mypage h2 {
    font-size: 1.5rem;
  }

  .btn {
    width: 100%;
    margin-bottom: 0.5rem;
  }

  .btn.me-2 {
    margin-right: 0 !important;
  }
}
</style>
