<!-- views/NotFoundView.vue -->
<template>
  <div class="not-found">
    <div class="container text-center">
      <div class="error-content">
        <h1 class="display-1 mb-4">404</h1>
        <h2 class="mb-3">페이지를 찾을 수 없습니다</h2>
        <p class="lead text-muted mb-5">
          요청하신 페이지가 존재하지 않거나 이동되었습니다.
        </p>
        
        <div class="brick-wall mb-5">
          <h1 class="display-1">🧱🧱🧱</h1>
          <p class="text-muted">막다른 벽에 도달했습니다</p>
        </div>

        <div class="action-buttons">
          <router-link to="/" class="btn btn-primary btn-lg me-3">
            홈으로 가기
          </router-link>
          <button @click="$router.back()" class="btn btn-outline-secondary btn-lg">
            이전 페이지
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.not-found {
  min-height: 80vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 3rem 0;
}

.error-content {
  animation: fadeIn 0.5s;
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}
</style>