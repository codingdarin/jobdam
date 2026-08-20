<template>
  <div class="badge-list">
    <h5 class="mb-3">🏆 획득 배지 ({{ unlockedCount }}/{{ allBadges.length }})</h5>

    <div class="badges-grid">
      <div
        v-for="badge in allBadges"
        :key="badge.id"
        class="badge-card"
        :class="{ unlocked: badge.unlocked, locked: !badge.unlocked }"
        :title="badge.description"
      >
        <div class="badge-icon">
          {{ badge.unlocked ? badge.icon : '🔒' }}
        </div>
        <div class="badge-name">{{ badge.name }}</div>
        <div class="badge-description">{{ badge.description }}</div>
        <div v-if="badge.unlocked && badge.unlockedAt" class="badge-date">
          <small>{{ formatDate(badge.unlockedAt) }}</small>
        </div>
        <div v-else class="badge-requirement">
          <small>{{ badge.requirement }}</small>
        </div>
      </div>
    </div>

    <!-- 배지가 없을 때 -->
    <div v-if="allBadges.length === 0" class="empty-state">
      <p class="text-muted">아직 획득한 배지가 없습니다.</p>
      <small>다양한 활동을 통해 배지를 획득해보세요!</small>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useAuthStore } from '@/stores/auth'

const props = defineProps({
  badges: {
    type: Array,
    default: () => []
  },
  userStats: {
    type: Object,
    default: () => ({})
  }
})

// 사용자 정보 가져오기 (auth store에서)
const authStore = useAuthStore()

// 배지 조건 체크 함수
const checkBadgeCondition = (badgeId) => {
  const user = authStore.user
  const stats = props.userStats

  switch (badgeId) {
    case 'first_step':
      return true // 회원가입만 하면 자동 획득

    case 'experience_sharer':
      return (stats.postsCount || 0) >= 1

    case 'active_writer':
      return (stats.postsCount || 0) >= 10

    case 'commentator':
      return (stats.commentsCount || 0) >= 50

    case 'reviewer':
      return (stats.reviewsCount || 0) >= 10

    case 'bookmark_collector':
      return (stats.bookmarksCount || 0) >= 20

    case 'level_5':
      return (user?.hammer_level || 1) >= 5

    case 'level_10':
      return (user?.hammer_level || 1) >= 10

    case 'early_bird':
      // 2025년 1월 1일 이전 가입자
      if (!user?.created_at) return false
      const joinDate = new Date(user.created_at)
      const cutoffDate = new Date('2025-01-01')
      return joinDate < cutoffDate

    case 'helper':
      // TODO: 도움이 됐어요 기능 구현 후 활성화
      return false

    case 'popular':
      // TODO: 좋아요 집계 기능 구현 후 활성화
      return false

    case 'success_story':
      return user?.is_employed || false

    default:
      return false
  }
}

// 모든 가능한 배지 정의
const badgeDefinitions = [
  {
    id: 'first_step',
    name: '첫 걸음',
    icon: '🔰',
    description: '회원가입을 완료했어요',
    requirement: '회원가입 완료'
  },
  {
    id: 'experience_sharer',
    name: '경험 공유자',
    icon: '📝',
    description: '첫 게시글을 작성했어요',
    requirement: '게시글 1개 작성'
  },
  {
    id: 'active_writer',
    name: '활발한 작성자',
    icon: '✍️',
    description: '게시글 10개를 작성했어요',
    requirement: '게시글 10개 작성'
  },
  {
    id: 'commentator',
    name: '소통왕',
    icon: '💬',
    description: '댓글 50개를 작성했어요',
    requirement: '댓글 50개 작성'
  },
  {
    id: 'reviewer',
    name: '후기 마스터',
    icon: '⭐',
    description: '정책 후기 10개를 작성했어요',
    requirement: '후기 10개 작성'
  },
  {
    id: 'bookmark_collector',
    name: '정보 수집가',
    icon: '📌',
    description: '정책 20개를 북마크했어요',
    requirement: '북마크 20개'
  },
  {
    id: 'level_5',
    name: '단단한 망치',
    icon: '🔨',
    description: '레벨 5에 도달했어요',
    requirement: '레벨 5 달성'
  },
  {
    id: 'level_10',
    name: '강철 망치',
    icon: '⚡',
    description: '레벨 10에 도달했어요',
    requirement: '레벨 10 달성'
  },
  {
    id: 'early_bird',
    name: '얼리버드',
    icon: '🌅',
    description: '서비스 초기 가입자',
    requirement: '초기 가입'
  },
  {
    id: 'helper',
    name: '친절한 도우미',
    icon: '🤝',
    description: '도움이 되는 답변을 많이 남겼어요',
    requirement: '"도움이 됐어요" 50개'
  },
  {
    id: 'popular',
    name: '인기왕',
    icon: '🌟',
    description: '게시글이 좋아요 100개를 받았어요',
    requirement: '좋아요 100개 받기'
  },
  {
    id: 'success_story',
    name: '취업 성공',
    icon: '🎉',
    description: '취업에 성공했어요!',
    requirement: '취업 성공 등록'
  }
]

// 사용자가 획득한 배지와 전체 배지 통합 (조건 체크 포함)
const allBadges = computed(() => {
  return badgeDefinitions.map(def => {
    const userBadge = props.badges.find(b => b.id === def.id || b.badge_id === def.id)
    const conditionMet = checkBadgeCondition(def.id)

    return {
      ...def,
      unlocked: conditionMet || !!userBadge,
      unlockedAt: userBadge?.unlocked_at || userBadge?.created_at || (conditionMet ? new Date().toISOString() : null)
    }
  })
})

const unlockedCount = computed(() => {
  return allBadges.value.filter(b => b.unlocked).length
})

const formatDate = (dateString) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString('ko-KR', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}
</script>

<style scoped>
.badge-list {
  margin-top: 1.5rem;
}

.badges-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
  gap: 15px;
}

.badge-card {
  background: white;
  border: 2px solid #e0e0e0;
  border-radius: 12px;
  padding: 20px 15px;
  text-align: center;
  transition: all 0.3s ease;
  cursor: pointer;
  position: relative;
  overflow: hidden;
}

.badge-card.unlocked {
  border-color: var(--secondary);
  background: linear-gradient(135deg, #fff 0%, #f0fffe 100%);
}

.badge-card.unlocked:hover {
  transform: translateY(-5px) scale(1.05);
  box-shadow: 0 8px 20px rgba(78, 205, 196, 0.3);
}

.badge-card.locked {
  opacity: 0.5;
  background: #f5f5f5;
}

.badge-card.locked:hover {
  opacity: 0.7;
}

.badge-card.unlocked::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: linear-gradient(
    45deg,
    transparent,
    rgba(255, 255, 255, 0.3),
    transparent
  );
  animation: shine 3s infinite;
}

@keyframes shine {
  0% {
    transform: translateX(-100%) translateY(-100%) rotate(45deg);
  }
  100% {
    transform: translateX(100%) translateY(100%) rotate(45deg);
  }
}

.badge-icon {
  font-size: 3rem;
  margin-bottom: 10px;
  animation: bounce 2s infinite;
}

.badge-card.locked .badge-icon {
  animation: none;
  filter: grayscale(100%);
}

@keyframes bounce {
  0%, 100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-5px);
  }
}

.badge-name {
  font-weight: bold;
  color: #333;
  margin-bottom: 8px;
  font-size: 0.95rem;
}

.badge-description {
  font-size: 0.75rem;
  color: #666;
  line-height: 1.4;
  margin-bottom: 8px;
  min-height: 32px;
}

.badge-date {
  font-size: 0.7rem;
  color: var(--secondary);
  font-weight: 600;
}

.badge-requirement {
  font-size: 0.7rem;
  color: #999;
  font-style: italic;
}

.empty-state {
  text-align: center;
  padding: 3rem 1rem;
}

.empty-state p {
  margin-bottom: 0.5rem;
}

@media (max-width: 768px) {
  .badges-grid {
    grid-template-columns: repeat(auto-fill, minmax(120px, 1fr));
    gap: 12px;
  }

  .badge-card {
    padding: 15px 10px;
  }

  .badge-icon {
    font-size: 2.5rem;
  }
}

@media (max-width: 576px) {
  .badges-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
</style>
