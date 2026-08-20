<template>
  <router-link
    :to="`/community/${post.id}`"
    class="flyer-card"
    :class="getCategoryClass(post.category)"
  >
    <span v-if="post.is_hot" class="flyer-badge">HOT</span>
    <span v-else-if="isNew(post.created_at)" class="flyer-badge">NEW</span>

    <h3 class="flyer-title">{{ post.title }}</h3>
    <div class="flyer-meta">{{ post.user?.username }} | {{ formatDate(post.created_at) }}</div>
    <p class="flyer-preview">{{ post.content }}</p>
    <div class="flyer-stats">
      <span>💬 {{ post.comment_count || 0 }}</span>
      <span>👍 {{ post.like_count || 0 }}</span>
      <span>👁️ {{ post.view_count || 0 }}</span>
    </div>
  </router-link>
</template>

<script setup>
import { defineProps } from 'vue'

const props = defineProps({
  post: {
    type: Object,
    required: true
  }
})

const getCategoryClass = (category) => {
  const categoryMap = {
    'info': 'tip',
    'question': 'question',
    'success': 'success-story',
    'review': 'review'
  }
  return categoryMap[category] || 'tip'
}

const isNew = (dateString) => {
  const postDate = new Date(dateString)
  const now = new Date()
  const diffHours = (now - postDate) / (1000 * 60 * 60)
  return diffHours < 24
}

const formatDate = (dateString) => {
  const date = new Date(dateString)
  const now = new Date()
  const diffMs = now - date
  const diffHours = Math.floor(diffMs / (1000 * 60 * 60))
  const diffDays = Math.floor(diffMs / (1000 * 60 * 60 * 24))

  if (diffHours < 1) {
    const diffMins = Math.floor(diffMs / (1000 * 60))
    return `${diffMins}분 전`
  } else if (diffHours < 24) {
    return `${diffHours}시간 전`
  } else if (diffDays < 7) {
    return `${diffDays}일 전`
  } else {
    return date.toLocaleDateString('ko-KR')
  }
}
</script>

<style scoped>
.flyer-card {
  background: var(--paper-white);
  padding: 25px;
  border-radius: 8px;
  box-shadow: 0 4px 8px rgba(0,0,0,0.2);
  transform: rotate(-2deg);
  transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  cursor: pointer;
  position: relative;
  overflow: hidden;
  text-decoration: none;
  display: block;
}

.flyer-card:nth-child(even) {
  transform: rotate(2deg);
}

.flyer-card:nth-child(3n) {
  transform: rotate(-3deg);
}

.flyer-card:hover {
  transform: rotate(0deg) translateY(-15px) scale(1.05);
  box-shadow: 0 15px 30px rgba(0,0,0,0.4);
  z-index: 10;
}

.flyer-card::before {
  content: '📌';
  position: absolute;
  top: -10px;
  left: 50%;
  transform: translateX(-50%);
  font-size: 2.5em;
  filter: drop-shadow(2px 2px 3px rgba(0,0,0,0.3));
}

.flyer-card.tip {
  border-top: 5px solid var(--tip);
}

.flyer-card.question {
  border-top: 5px solid var(--question);
}

.flyer-card.success-story {
  border-top: 5px solid var(--success-story);
}

.flyer-card.review {
  border-top: 5px solid var(--review);
}

.flyer-title {
  font-size: 1.3rem;
  font-weight: bold;
  margin: 20px 0 10px;
  color: #333;
}

.flyer-meta {
  font-size: 0.9rem;
  color: #666;
  margin-bottom: 15px;
}

.flyer-preview {
  color: #555;
  line-height: 1.6;
  margin-bottom: 15px;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.flyer-stats {
  display: flex;
  gap: 15px;
  font-size: 0.9rem;
  color: #777;
}

.flyer-badge {
  position: absolute;
  top: 10px;
  right: 10px;
  background: var(--primary);
  color: white;
  padding: 5px 12px;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: bold;
  transform: rotate(10deg);
  box-shadow: 2px 2px 5px rgba(0,0,0,0.2);
}
</style>
