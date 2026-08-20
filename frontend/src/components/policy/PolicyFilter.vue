<template>
  <div class="filter-section">
    <div class="row g-3">
      <!-- 정렬 선택 -->
      <div class="col-md-2 col-sm-6">
        <label class="form-label small">정렬</label>
        <select v-model="filters.ordering" class="form-select" @change="handleFilterChange">
          <option value="-application_start">최신순</option>
          <option value="-view_count">인기순</option>
          <option value="application_end">마감 임박순</option>
        </select>
      </div>

      <!-- 카테고리 선택 -->
      <div class="col-md-2 col-sm-6">
        <label class="form-label small">카테고리</label>
        <select v-model="filters.category" class="form-select" @change="handleFilterChange">
          <option value="">전체</option>
          <option value="인턴">인턴</option>
          <option value="중소기업">중소기업</option>
          <option value="벤처">벤처</option>
          <option value="교육지원">교육지원</option>
          <option value="장기미취업청년">장기미취업청년</option>
          <option value="청년가장">청년가장</option>
          <option value="대출">대출</option>
          <option value="보조금">보조금</option>
          <option value="바우처">바우처</option>
          <option value="맞춤형상담서비스">맞춤형상담서비스</option>
          <option value="해외진출">해외진출</option>
        </select>
      </div>

      <!-- 지역 선택 -->
      <div class="col-md-2 col-sm-6">
        <label class="form-label small">지역</label>
        <select v-model="filters.region" class="form-select" @change="handleFilterChange">
          <option value="">전국</option>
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

      <!-- 검색어 입력 -->
      <div class="col-md-4 col-sm-8">
        <label class="form-label small">검색어</label>
        <input
          type="text"
          v-model="filters.keyword"
          class="form-control"
          placeholder="제목 또는 내용 검색"
          @keyup.enter="handleSearch"
        >
      </div>

      <!-- 검색 버튼 -->
      <div class="col-md-2 col-sm-4">
        <label class="form-label small d-none d-md-block">&nbsp;</label>
        <button @click="handleSearch" class="btn btn-primary w-100">
          🔍 검색
        </button>
      </div>
    </div>

    <!-- 필터 초기화 -->
    <div class="row mt-2">
      <div class="col-12 text-end">
        <button
          v-if="hasActiveFilters"
          @click="handleReset"
          class="btn btn-sm btn-outline-secondary"
        >
          ✕ 필터 초기화
        </button>
      </div>
    </div>

    <!-- 활성 필터 태그 -->
    <div v-if="hasActiveFilters" class="active-filters mt-3">
      <small class="text-muted me-2">활성 필터:</small>
      <span v-if="filters.category" class="filter-tag">
        {{ getCategoryLabel(filters.category) }}
        <button @click="clearFilter('category')" class="btn-close-tag">×</button>
      </span>
      <span v-if="filters.region" class="filter-tag">
        {{ filters.region }}
        <button @click="clearFilter('region')" class="btn-close-tag">×</button>
      </span>
      <span v-if="filters.keyword" class="filter-tag">
        "{{ filters.keyword }}"
        <button @click="clearFilter('keyword')" class="btn-close-tag">×</button>
      </span>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch } from 'vue'
import { usePolicyStore } from '@/stores/policy'

const emit = defineEmits(['filter-change', 'search'])
const policyStore = usePolicyStore()

// 저장된 필터로 초기화
const filters = ref({
  ordering: policyStore.savedFilters.ordering || '-application_start',
  category: policyStore.savedFilters.category || '',
  region: policyStore.savedFilters.region || '',
  keyword: policyStore.savedFilters.keyword || ''
})

// Store의 필터가 변경되면 동기화
watch(() => policyStore.savedFilters, (newFilters) => {
  filters.value = { ...newFilters }
}, { deep: true })

const hasActiveFilters = computed(() => {
  return filters.value.category || filters.value.region || filters.value.keyword
})

const getCategoryLabel = (category) => {
  // 카테고리가 한글이므로 그대로 반환
  return category
}

const handleFilterChange = () => {
  emit('filter-change', { ...filters.value })
}

const handleSearch = () => {
  emit('search', { ...filters.value })
  emit('filter-change', { ...filters.value })
}

const handleReset = () => {
  filters.value = {
    ordering: '-application_start',
    category: '',
    region: '',
    keyword: ''
  }
  emit('filter-change', { ...filters.value })
  emit('search', { ...filters.value })
}

const clearFilter = (key) => {
  filters.value[key] = ''
  emit('filter-change', { ...filters.value })
  emit('search', { ...filters.value })
}
</script>

<style scoped>
.filter-section {
  background: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  margin-bottom: 2rem;
}

.form-label {
  font-weight: 600;
  color: #555;
  margin-bottom: 0.5rem;
}

.form-select,
.form-control {
  border: 2px solid #e0e0e0;
  transition: all 0.3s ease;
}

.form-select:focus,
.form-control:focus {
  border-color: var(--secondary);
  box-shadow: 0 0 0 0.2rem rgba(78, 205, 196, 0.25);
}

.active-filters {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
}

.filter-tag {
  display: inline-flex;
  align-items: center;
  background: var(--secondary);
  color: white;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 0.85rem;
  gap: 6px;
}

.btn-close-tag {
  background: none;
  border: none;
  color: white;
  font-size: 1.2rem;
  line-height: 1;
  cursor: pointer;
  padding: 0;
  margin-left: 4px;
  opacity: 0.8;
  transition: opacity 0.2s;
}

.btn-close-tag:hover {
  opacity: 1;
}

@media (max-width: 768px) {
  .filter-section {
    padding: 15px;
  }

  .form-label.small {
    font-size: 0.9rem;
  }
}
</style>
