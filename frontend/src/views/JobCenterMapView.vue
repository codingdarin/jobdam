<template>
  <div class="job-center-map-view">
    <!-- 지역 선택 사이드바 -->
    <div class="region-sidebar" :class="{ 'collapsed': sidebarCollapsed }">
      <div class="sidebar-header">
        <h5 class="mb-0 fw-bold">
          <i class="bi bi-geo-alt-fill"></i> 지역 선택
        </h5>
        <button class="btn btn-sm btn-link" @click="toggleSidebar">
          <i class="bi" :class="sidebarCollapsed ? 'bi-chevron-right' : 'bi-chevron-left'"></i>
        </button>
      </div>

      <div class="sidebar-content" v-if="!sidebarCollapsed">
        <!-- 시/도 선택 -->
        <div class="region-section">
          <label class="form-label fw-bold">
            <i class="bi bi-1-circle-fill text-primary"></i> 시/도 선택
          </label>
          <select v-model="selectedProvince" class="form-select" @change="onProvinceChange">
            <option value="">선택하세요</option>
            <option v-for="region in regionList" :key="region.key" :value="region.key">
              {{ region.name }}
            </option>
          </select>
        </div>

        <!-- 시/군/구 선택 -->
        <div class="region-section" v-if="selectedProvince">
          <label class="form-label fw-bold">
            <i class="bi bi-2-circle-fill text-primary"></i> 시/군/구 선택
          </label>
          <select v-model="selectedDistrict" class="form-select">
            <option value="">전체</option>
            <option v-for="district in districtList" :key="district.name" :value="district">
              {{ district.name }}
            </option>
          </select>
        </div>

        <!-- 검색 반경 -->
        <div class="region-section" v-if="selectedProvince">
          <label class="form-label fw-bold">
            <i class="bi bi-3-circle-fill text-primary"></i> 검색 반경
          </label>
          <select v-model.number="searchRadius" class="form-select">
            <option :value="2000">2km</option>
            <option :value="5000">5km</option>
            <option :value="10000">10km</option>
            <option :value="20000">20km</option>
          </select>
        </div>

        <!-- 검색 버튼 -->
        <button
          v-if="selectedProvince"
          class="btn btn-primary w-100 btn-lg shadow-sm"
          @click="searchByRegion"
        >
          <i class="bi bi-search"></i> 취업지원센터 찾기
        </button>

        <hr class="my-3" v-if="selectedProvince">

        <!-- 빠른 검색 -->
        <div class="quick-search">
          <label class="form-label fw-bold text-muted">빠른 검색</label>
          <div class="d-grid gap-2">
            <button class="btn btn-sm btn-outline-primary" @click="goToMulticampus">
              <i class="bi bi-building"></i> 멀티캠퍼스 역삼
            </button>
            <button class="btn btn-sm btn-outline-success" @click="getCurrentLocation">
              <i class="bi bi-geo-alt-fill"></i> 내 현재 위치
            </button>
          </div>
        </div>
      </div>

      <!-- 축소된 상태 표시 -->
      <div class="sidebar-collapsed-content" v-if="sidebarCollapsed">
        <button class="btn btn-link" @click="toggleSidebar" title="지역 선택 열기">
          <i class="bi bi-geo-alt-fill fs-4"></i>
        </button>
      </div>
    </div>

    <!-- 지역 선택 모달 (이전 버전 유지) -->
    <div v-if="showModal" class="location-modal" @click="closeModal">
      <div class="modal-dialog modal-dialog-centered">
        <div class="modal-content shadow-lg border-0">
          <div class="modal-header border-0">
            <h5 class="modal-title fw-bold">지역 선택</h5>
            <button type="button" class="btn-close" @click="closeModal"></button>
          </div>
          <div class="modal-body">
            <div class="d-grid gap-2">
              <button class="btn btn-outline-primary" @click="goToMulticampus">
                <i class="bi bi-building"></i> 멀티캠퍼스 역삼
              </button>
              <div class="input-group" @click.stop>
                <input
                  v-model="modalAddress"
                  type="text"
                  class="form-control"
                  placeholder="주소 또는 지역명 입력"
                  @keyup.enter="searchModalAddress"
                  @click.stop
                />
                <button class="btn btn-primary" @click.stop="searchModalAddress">
                  <i class="bi bi-search"></i>
                </button>
              </div>
              <button class="btn btn-outline-success" @click="getCurrentLocation">
                <i class="bi bi-geo-alt-fill"></i> 내 현재 위치
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="container">
      <!-- 지도 섹션 -->
      <div class="map-wrapper">
        <!-- 컨트롤 패널 -->
        <div class="control-panel">
          <div class="d-flex align-items-center gap-2">
            <button class="btn btn-sm btn-primary shadow-sm" @click="refreshLocation">
              <i class="bi bi-arrow-clockwise"></i> 새로고침
            </button>
            <button class="btn btn-sm btn-outline-primary shadow-sm" @click="showLocationModal">
              <i class="bi bi-geo-alt"></i> 지역 변경
            </button>
            <select v-model.number="searchRadius" class="form-select form-select-sm shadow-sm" @change="searchNearbyPlaces" style="width: auto;">
              <option :value="2000">2km</option>
              <option :value="5000">5km</option>
              <option :value="10000">10km</option>
              <option :value="20000">20km</option>
            </select>
            <span class="badge bg-primary ms-auto" v-if="nearbyCenters.length > 0">
              {{ nearbyCenters.length }}개 발견
            </span>
          </div>
        </div>

        <!-- 지도 -->
        <div id="map" class="kakao-map"></div>
      </div>

      <!-- 하단 컨텐츠 영역 -->
      <div class="row g-3">
        <!-- 선택된 센터 상세 정보 -->
        <div class="col-lg-5" v-if="selectedCenter">
          <div class="card border-0 shadow-lg h-100">
            <div class="card-header bg-primary text-white border-0">
              <div class="d-flex justify-content-between align-items-center">
                <h5 class="mb-0">
                  <i class="bi bi-pin-map-fill"></i> 선택된 센터
                </h5>
                <button class="btn btn-sm btn-light" @click="closeInfoPanel">
                  <i class="bi bi-x-lg"></i>
                </button>
              </div>
            </div>
            <div class="card-body">
              <h4 class="fw-bold mb-3">{{ selectedCenter.name }}</h4>

              <div class="info-item mb-3">
                <div class="d-flex align-items-start">
                  <i class="bi bi-geo-alt-fill text-danger me-2 mt-1"></i>
                  <div>
                    <small class="text-muted d-block">주소</small>
                    <span>{{ selectedCenter.address }}</span>
                  </div>
                </div>
              </div>

              <div class="info-item mb-3" v-if="selectedCenter.phone">
                <div class="d-flex align-items-start">
                  <i class="bi bi-telephone-fill text-success me-2 mt-1"></i>
                  <div>
                    <small class="text-muted d-block">전화번호</small>
                    <a :href="`tel:${selectedCenter.phone}`" class="text-decoration-none">
                      {{ selectedCenter.phone }}
                    </a>
                  </div>
                </div>
              </div>

              <div class="info-item mb-3" v-if="selectedCenter.distance">
                <div class="d-flex align-items-start">
                  <i class="bi bi-rulers text-primary me-2 mt-1"></i>
                  <div>
                    <small class="text-muted d-block">거리</small>
                    <span class="badge bg-light text-dark">{{ formatDistance(selectedCenter.distance) }}</span>
                  </div>
                </div>
              </div>

              <div class="info-item mb-3" v-if="selectedCenter.description">
                <div class="d-flex align-items-start">
                  <i class="bi bi-info-circle-fill text-info me-2 mt-1"></i>
                  <div>
                    <small class="text-muted d-block">분류</small>
                    <span>{{ selectedCenter.description }}</span>
                  </div>
                </div>
              </div>

              <hr class="my-3">

              <div class="d-grid gap-2">
                <button class="btn btn-primary" @click="showRoute('multicampus')">
                  <i class="bi bi-signpost-2"></i> 멀티캠퍼스 역삼에서 경로 보기
                </button>
                <button class="btn btn-outline-primary" @click="showRoute('myLocation')" v-if="myActualLocation">
                  <i class="bi bi-geo-alt"></i> 내 위치에서 경로 보기
                </button>
                <button class="btn btn-outline-secondary" @click="clearRoute" v-if="currentRoute">
                  <i class="bi bi-x-circle"></i> 경로 지우기
                </button>
              </div>
            </div>
          </div>
        </div>

        <!-- 검색 결과 리스트 -->
        <div :class="selectedCenter ? 'col-lg-7' : 'col-12'">
          <div class="card border-0 shadow-sm">
            <div class="card-header bg-white border-0">
              <h5 class="mb-0 fw-bold">
                <i class="bi bi-list-ul"></i> 근처 취업지원센터
                <span class="badge bg-primary ms-2">{{ nearbyCenters.length }}</span>
              </h5>
            </div>
            <div class="card-body p-0">
              <div v-if="nearbyCenters.length === 0" class="text-center py-5 text-muted">
                <i class="bi bi-search display-4 d-block mb-3"></i>
                <p>검색된 취업지원센터가 없습니다.</p>
                <button class="btn btn-primary" @click="showLocationModal">
                  다른 지역 검색하기
                </button>
              </div>

              <div v-else class="list-group list-group-flush">
                <a
                  v-for="(center, index) in nearbyCenters"
                  :key="center.id"
                  href="#"
                  class="list-group-item list-group-item-action"
                  :class="{ 'active': selectedCenter?.id === center.id }"
                  @click.prevent="selectCenter(center)"
                >
                  <div class="d-flex w-100 justify-content-between align-items-start">
                    <div class="flex-grow-1">
                      <div class="d-flex align-items-center mb-1">
                        <span class="badge bg-primary me-2">{{ index + 1 }}</span>
                        <h6 class="mb-0 fw-bold">{{ center.name }}</h6>
                      </div>
                      <p class="mb-1 small text-muted">
                        <i class="bi bi-geo-alt"></i> {{ center.address }}
                      </p>
                      <div class="d-flex gap-2 flex-wrap">
                        <span class="badge bg-light text-dark" v-if="center.distance">
                          <i class="bi bi-rulers"></i> {{ formatDistance(center.distance) }}
                        </span>
                        <span class="badge bg-light text-dark" v-if="center.phone">
                          <i class="bi bi-telephone"></i> {{ center.phone }}
                        </span>
                      </div>
                    </div>
                    <i class="bi bi-chevron-right text-muted"></i>
                  </div>
                </a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 로딩 스피너 -->
    <div v-if="isLoading" class="loading-overlay">
      <div class="spinner-border text-primary" role="status" style="width: 3rem; height: 3rem;">
        <span class="visually-hidden">로딩 중...</span>
      </div>
      <p class="mt-3 fw-bold">검색 중...</p>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { getAllJobCenters, getNearbyJobCenters, getRoute } from '@/api/jobCenter'
import { REGIONS, getRegionList, getDistrictList } from '@/data/regions'

// 멀티캠퍼스 역삼 좌표
const MULTICAMPUS_LAT = 37.5012743
const MULTICAMPUS_LNG = 127.039585

// 상태 관리
const map = ref(null)
const markerData = ref([]) // 마커와 인포윈도우를 함께 관리
const nearbyCenters = ref([])
const selectedCenter = ref(null)
const currentRoute = ref(null)
const searchRadius = ref(5000)
const isLoading = ref(false)
const showModal = ref(false)
const modalAddress = ref('')
const currentLocation = ref({
  lat: MULTICAMPUS_LAT,
  lng: MULTICAMPUS_LNG
})

// 실제 GPS 위치 (내 현재 위치 버튼으로만 업데이트)
const myActualLocation = ref(null)

// 특수 마커들
const multicampusMarker = ref(null)
const myLocationMarker = ref(null)

// 지역 선택 관련
const sidebarCollapsed = ref(false)
const selectedProvince = ref('')
const selectedDistrict = ref('')
const regionList = ref(getRegionList())
const districtList = computed(() => {
  if (!selectedProvince.value) return []
  return getDistrictList(selectedProvince.value)
})

// Debounce 타이머
let dragSearchTimeout = null

// 지도 초기화
const initMap = () => {
  if (!window.kakao || !window.kakao.maps) {
    alert('Kakao Maps API를 로드할 수 없습니다.')
    return
  }

  const container = document.getElementById('map')

  if (!container) {
    return
  }

  const options = {
    center: new window.kakao.maps.LatLng(MULTICAMPUS_LAT, MULTICAMPUS_LNG),
    level: 5
  }

  map.value = new window.kakao.maps.Map(container, options)

  // 지도 크기 재조정 (높이가 0일 경우 대비)
  setTimeout(() => {
    if (map.value) {
      map.value.relayout()
    }
  }, 100)

  // 멀티캠퍼스 역삼 마커 추가
  addMulticampusMarker()

  // 지도 드래그 종료 시 현재 위치로 자동 검색 (debounce 적용)
  window.kakao.maps.event.addListener(map.value, 'dragend', () => {
    const center = map.value.getCenter()
    currentLocation.value = {
      lat: center.getLat(),
      lng: center.getLng()
    }

    // 이전 타이머가 있으면 취소
    if (dragSearchTimeout) {
      clearTimeout(dragSearchTimeout)
    }

    // 500ms 후에 검색 실행 (드래그를 계속하면 검색 안 됨)
    dragSearchTimeout = setTimeout(() => {
      searchNearbyPlaces(false)
    }, 500)
  })

  // 자동으로 현재 위치 가져오고 근처 센터 검색
  autoLoadNearbyPlaces()
}

// 멀티캠퍼스 역삼 마커 추가
const addMulticampusMarker = () => {
  const position = new window.kakao.maps.LatLng(MULTICAMPUS_LAT, MULTICAMPUS_LNG)
  const marker = new window.kakao.maps.Marker({
    position,
    map: map.value,
    title: '멀티캠퍼스 역삼 (출발지)',
    image: new window.kakao.maps.MarkerImage(
      'https://t1.daumcdn.net/localimg/localimages/07/mapapidoc/markerStar.png',
      new window.kakao.maps.Size(24, 35)
    )
  })

  // 인포윈도우 생성
  const infoContent = `
    <div style="
      padding: 12px;
      min-width: 200px;
      font-family: 'Segoe UI', sans-serif;
      background: linear-gradient(135deg, #FFA500 0%, #FF6347 100%);
      color: white;
      border-radius: 12px;
      box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    ">
      <div style="font-weight: 700; font-size: 14px; margin-bottom: 5px; display: flex; align-items: center;">
        ⭐ 멀티캠퍼스 역삼
      </div>
      <div style="font-size: 11px; opacity: 0.95;">
        출발지로 설정된 위치
      </div>
    </div>
  `

  const infowindow = new window.kakao.maps.InfoWindow({
    content: infoContent,
    removable: false
  })

  // 마우스 오버 이벤트
  window.kakao.maps.event.addListener(marker, 'mouseover', () => {
    infowindow.open(map.value, marker)
  })

  multicampusMarker.value = { marker, infowindow }
}

// 내 위치 마커 추가/업데이트
const updateMyLocationMarker = (lat, lng) => {
  const position = new window.kakao.maps.LatLng(lat, lng)

  // 기존 마커가 있으면 제거
  if (myLocationMarker.value) {
    myLocationMarker.value.marker.setMap(null)
    if (myLocationMarker.value.infowindow) {
      myLocationMarker.value.infowindow.close()
    }
  }

  // 새 마커 생성
  const marker = new window.kakao.maps.Marker({
    position,
    map: map.value,
    title: '내 위치',
    image: new window.kakao.maps.MarkerImage(
      'https://t1.daumcdn.net/localimg/localimages/07/mapapidoc/marker_red.png',
      new window.kakao.maps.Size(24, 35)
    )
  })

  // 인포윈도우 생성
  const infoContent = `
    <div style="
      padding: 12px;
      min-width: 150px;
      font-family: 'Segoe UI', sans-serif;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white;
      border-radius: 12px;
      box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    ">
      <div style="font-weight: 700; font-size: 14px; margin-bottom: 5px; display: flex; align-items: center;">
        📍 내 위치
      </div>
      <div style="font-size: 11px; opacity: 0.95;">
        현재 검색 중심점
      </div>
    </div>
  `

  const infowindow = new window.kakao.maps.InfoWindow({
    content: infoContent,
    removable: false
  })

  // 마우스 오버 이벤트
  window.kakao.maps.event.addListener(marker, 'mouseover', () => {
    infowindow.open(map.value, marker)
  })

  myLocationMarker.value = { marker, infowindow }
}

// 자동으로 근처 취업지원센터 검색 (페이지 로드 시)
const autoLoadNearbyPlaces = () => {
  // 사용자 위치 가져오기 시도 (자동 실행이므로 조용히 처리)
  if (navigator.geolocation) {
    navigator.geolocation.getCurrentPosition(
      (position) => {
        const lat = position.coords.latitude
        const lng = position.coords.longitude

        currentLocation.value = { lat, lng }
        const coords = new window.kakao.maps.LatLng(lat, lng)
        map.value.setCenter(coords)

        searchNearbyPlaces()
      },
      (error) => {
        // 위치 정보 실패 시 멀티캠퍼스 역삼 위치로 검색
        searchNearbyPlaces()
      }
    )
  } else {
    // Geolocation 지원하지 않으면 멀티캠퍼스 역삼 위치로 검색
    searchNearbyPlaces()
  }
}

// 사이드바 토글
const toggleSidebar = () => {
  sidebarCollapsed.value = !sidebarCollapsed.value
}

// 시/도 변경 시
const onProvinceChange = () => {
  selectedDistrict.value = ''
}

// 지역으로 검색
const searchByRegion = () => {
  if (!selectedProvince.value) {
    alert('시/도를 선택해주세요.')
    return
  }

  let coords
  if (selectedDistrict.value) {
    // 시/군/구가 선택된 경우
    coords = selectedDistrict.value.coords
  } else {
    // 시/도만 선택된 경우
    coords = REGIONS[selectedProvince.value].coords
  }

  // 좌표로 지도 이동
  const position = new window.kakao.maps.LatLng(coords.lat, coords.lng)
  map.value.setCenter(position)
  map.value.setLevel(5)

  // 현재 위치 업데이트
  currentLocation.value = {
    lat: coords.lat,
    lng: coords.lng
  }

  // 검색 실행
  searchNearbyPlaces()
}

// 위치 새로고침
const refreshLocation = () => {
  autoLoadNearbyPlaces()
}

// 모달 열기
const showLocationModal = () => {
  showModal.value = true
}

// 모달 닫기
const closeModal = () => {
  showModal.value = false
  modalAddress.value = ''
}

// 모달에서 주소 검색
const searchModalAddress = () => {
  if (!modalAddress.value.trim()) {
    alert('주소를 입력해주세요.')
    return
  }

  if (!window.kakao || !window.kakao.maps) {
    alert('지도가 아직 로드되지 않았습니다.')
    return
  }

  const geocoder = new window.kakao.maps.services.Geocoder()

  geocoder.addressSearch(modalAddress.value, (result, status) => {
    if (status === window.kakao.maps.services.Status.OK) {
      const coords = new window.kakao.maps.LatLng(result[0].y, result[0].x)

      currentLocation.value = {
        lat: parseFloat(result[0].y),
        lng: parseFloat(result[0].x)
      }

      map.value.setCenter(coords)
      map.value.setLevel(5)

      searchNearbyPlaces()
      closeModal()
    } else {
      alert('주소를 찾을 수 없습니다. 다시 시도해주세요.')
    }
  })
}

// Kakao Places API로 근처 취업지원센터 검색 (최대 5개)
const searchNearbyPlaces = (adjustBounds = true) => {
  if (!window.kakao || !window.kakao.maps) {
    alert('지도가 아직 로드되지 않았습니다.')
    return
  }

  isLoading.value = true
  clearMarkers()

  const ps = new window.kakao.maps.services.Places()

  const options = {
    location: new window.kakao.maps.LatLng(currentLocation.value.lat, currentLocation.value.lng),
    radius: searchRadius.value,
    size: 15
  }

  ps.keywordSearch('취업지원센터', (data, status) => {
    isLoading.value = false

    if (status === window.kakao.maps.services.Status.OK) {
      if (data.length === 0) {
        // 결과가 없을 때 조용히 빈 배열로 설정
        nearbyCenters.value = []
        return
      }

      // 거리 계산 및 정렬
      const centersWithDistance = data.map(place => ({
        id: place.id,
        name: place.place_name,
        address: place.address_name || place.road_address_name,
        latitude: parseFloat(place.y),
        longitude: parseFloat(place.x),
        phone: place.phone,
        description: place.category_name,
        distance: calculateDistance(
          currentLocation.value.lat,
          currentLocation.value.lng,
          parseFloat(place.y),
          parseFloat(place.x)
        )
      }))

      // 거리순 정렬 후 상위 5개만 선택
      centersWithDistance.sort((a, b) => a.distance - b.distance)
      nearbyCenters.value = centersWithDistance.slice(0, 5)

      // 마커 표시
      nearbyCenters.value.forEach((center, index) => {
        addCenterMarker(center, index)
      })

      // 검색 결과가 모두 보이도록 지도 범위 조정 (드래그 시에는 조정하지 않음)
      if (adjustBounds && nearbyCenters.value.length > 0) {
        const bounds = new window.kakao.maps.LatLngBounds()
        nearbyCenters.value.forEach(center => {
          bounds.extend(new window.kakao.maps.LatLng(center.latitude, center.longitude))
        })
        // 현재 위치도 범위에 포함
        bounds.extend(new window.kakao.maps.LatLng(currentLocation.value.lat, currentLocation.value.lng))
        map.value.setBounds(bounds)
      }

    } else if (status === window.kakao.maps.services.Status.ZERO_RESULT) {
      // 결과가 없을 때 조용히 빈 배열로 설정
      nearbyCenters.value = []
    } else {
      // 오류 발생 시에도 조용히 처리
      nearbyCenters.value = []
    }
  }, options)
}

// 거리 계산 (Haversine formula)
const calculateDistance = (lat1, lon1, lat2, lon2) => {
  const R = 6371000 // 지구 반지름 (미터)
  const dLat = (lat2 - lat1) * Math.PI / 180
  const dLon = (lon2 - lon1) * Math.PI / 180
  const a =
    Math.sin(dLat / 2) * Math.sin(dLat / 2) +
    Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
    Math.sin(dLon / 2) * Math.sin(dLon / 2)
  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a))
  return R * c
}

// 현재 위치 가져오기 (모달에서 사용)
const getCurrentLocation = () => {
  if (!navigator.geolocation) {
    alert('브라우저가 위치 정보를 지원하지 않습니다.')
    return
  }

  if (!window.kakao || !window.kakao.maps || !map.value) {
    alert('지도가 아직 로드되지 않았습니다.')
    return
  }

  isLoading.value = true

  navigator.geolocation.getCurrentPosition(
    (position) => {
      const lat = position.coords.latitude
      const lng = position.coords.longitude

      const coords = new window.kakao.maps.LatLng(lat, lng)
      map.value.setCenter(coords)
      map.value.setLevel(5)

      currentLocation.value = { lat, lng }

      // 실제 GPS 위치 저장 및 마커 추가
      myActualLocation.value = { lat, lng }
      updateMyLocationMarker(lat, lng)

      searchNearbyPlaces()
      closeModal()
    },
    (error) => {
      alert('위치 정보를 가져올 수 없습니다.')
      isLoading.value = false
    }
  )
}

// 멀티캠퍼스 역삼으로 이동 (모달에서 사용)
const goToMulticampus = () => {
  if (!window.kakao || !window.kakao.maps || !map.value) {
    alert('지도가 아직 로드되지 않았습니다.')
    return
  }

  const coords = new window.kakao.maps.LatLng(MULTICAMPUS_LAT, MULTICAMPUS_LNG)
  map.value.setCenter(coords)
  map.value.setLevel(5)

  currentLocation.value = {
    lat: MULTICAMPUS_LAT,
    lng: MULTICAMPUS_LNG
  }

  searchNearbyPlaces()
  closeModal()
}

// 센터 선택 (리스트에서 클릭)
const selectCenter = (center) => {
  selectedCenter.value = center
  const position = new window.kakao.maps.LatLng(center.latitude, center.longitude)
  map.value.setCenter(position)
  map.value.setLevel(3) // 줌인

  // 페이지 상단으로 스크롤
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

// 센터 마커 추가
const addCenterMarker = (center, index) => {
  const position = new window.kakao.maps.LatLng(center.latitude, center.longitude)

  const marker = new window.kakao.maps.Marker({
    position,
    map: map.value,
    title: center.name
  })

  // 인포윈도우 HTML 생성 (더 상세한 정보 포함)
  const infoContent = `
    <div style="
      padding: 15px;
      min-width: 250px;
      font-family: 'Segoe UI', sans-serif;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white;
      border-radius: 12px;
      box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    ">
      <div style="font-weight: 700; font-size: 15px; margin-bottom: 8px; display: flex; align-items: center;">
        <span style="
          background: rgba(255,255,255,0.3);
          padding: 2px 8px;
          border-radius: 12px;
          margin-right: 8px;
          font-size: 12px;
        ">${index + 1}</span>
        ${center.name}
      </div>
      <div style="font-size: 12px; opacity: 0.95; margin-bottom: 5px;">
        📍 ${center.address || '주소 정보 없음'}
      </div>
      ${center.phone ? `<div style="font-size: 12px; opacity: 0.95; margin-bottom: 5px;">📞 ${center.phone}</div>` : ''}
      ${center.distance ? `<div style="font-size: 12px; opacity: 0.95;">📏 ${formatDistance(center.distance)}</div>` : ''}
      <div style="margin-top: 10px; font-size: 11px; opacity: 0.8; text-align: center; border-top: 1px solid rgba(255,255,255,0.3); padding-top: 8px;">
        클릭하여 상세 정보 보기
      </div>
    </div>
  `

  // 인포윈도우 생성
  const infowindow = new window.kakao.maps.InfoWindow({
    content: infoContent,
    removable: false
  })

  // 마커 데이터 객체 생성
  const data = {
    marker,
    infowindow,
    center
  }

  // 마커에 마우스오버 이벤트 (인포윈도우는 다른 것이 열릴 때까지 유지)
  window.kakao.maps.event.addListener(marker, 'mouseover', () => {
    // 다른 모든 인포윈도우 닫기 (현재 것 제외)
    markerData.value.forEach(item => {
      if (item.infowindow !== infowindow) {
        item.infowindow.close()
      }
    })
    // 현재 인포윈도우 열기
    infowindow.open(map.value, marker)
  })

  // 마커 클릭 이벤트
  window.kakao.maps.event.addListener(marker, 'click', () => {
    selectCenter(center)
  })

  // 마커 데이터 배열에 추가
  markerData.value.push(data)
}

// 마커 제거
const clearMarkers = () => {
  markerData.value.forEach((data) => {
    // 인포윈도우 닫기
    data.infowindow.close()
    // 마커 제거
    data.marker.setMap(null)
  })
  markerData.value = []
}

// 경로 표시
const showRoute = async (startPoint = 'multicampus') => {
  if (!selectedCenter.value) return

  try {
    isLoading.value = true

    // 기존 경로 제거
    clearRoute()

    // 출발지 좌표 설정
    let startLat, startLng
    if (startPoint === 'myLocation') {
      if (!myActualLocation.value) {
        alert('먼저 "내 현재 위치" 버튼을 눌러 위치를 설정해주세요.')
        isLoading.value = false
        return
      }
      startLat = myActualLocation.value.lat
      startLng = myActualLocation.value.lng
    } else {
      startLat = MULTICAMPUS_LAT
      startLng = MULTICAMPUS_LNG
    }

    const response = await getRoute(
      startLat,
      startLng,
      selectedCenter.value.latitude,
      selectedCenter.value.longitude
    )

    // 백엔드 API 응답 구조: response.data
    const data = response.data

    if (data.routes && data.routes.length > 0) {
      const route = data.routes[0]
      const path = []

      // 경로 좌표 추출
      route.sections.forEach((section) => {
        section.roads.forEach((road) => {
          road.vertexes.forEach((vertex, index) => {
            if (index % 2 === 0) {
              path.push(
                new window.kakao.maps.LatLng(
                  road.vertexes[index + 1],
                  road.vertexes[index]
                )
              )
            }
          })
        })
      })

      // 폴리라인 그리기
      const polyline = new window.kakao.maps.Polyline({
        path,
        strokeWeight: 5,
        strokeColor: '#FF0000',
        strokeOpacity: 0.7,
        strokeStyle: 'solid'
      })

      polyline.setMap(map.value)
      currentRoute.value = polyline

      // 경로가 모두 보이도록 지도 범위 조정
      const bounds = new window.kakao.maps.LatLngBounds()
      path.forEach((point) => bounds.extend(point))
      map.value.setBounds(bounds)
    }
  } catch (error) {
    if (error.response?.data?.error) {
      alert(`경로 검색 실패: ${error.response.data.error}`)
    } else {
      alert('경로를 찾을 수 없습니다.')
    }
  } finally {
    isLoading.value = false
  }
}

// 경로 제거
const clearRoute = () => {
  if (currentRoute.value) {
    currentRoute.value.setMap(null)
    currentRoute.value = null
  }
}

// 정보 패널 닫기
const closeInfoPanel = () => {
  selectedCenter.value = null
  clearRoute()
}

// 거리 포맷
const formatDistance = (meters) => {
  if (meters < 1000) {
    return `${Math.round(meters)}m`
  } else {
    return `${(meters / 1000).toFixed(1)}km`
  }
}

// 생명주기
onMounted(() => {
  // 모바일 화면에서는 사이드바 기본 숨김
  if (window.innerWidth <= 991) {
    sidebarCollapsed.value = true
  }

  // Kakao Maps API가 로드될 때까지 대기
  if (window.kakao && window.kakao.maps) {
    initMap()
  } else {
    const checkKakao = setInterval(() => {
      if (window.kakao && window.kakao.maps) {
        clearInterval(checkKakao)
        initMap()
      }
    }, 100)

    // 10초 후에도 로드되지 않으면 중단
    setTimeout(() => {
      clearInterval(checkKakao)
      if (!map.value) {
        alert('Kakao Maps API를 로드할 수 없습니다.')
      }
    }, 10000)
  }
})

onUnmounted(() => {
  clearMarkers()
  clearRoute()
})
</script>

<style scoped>
.job-center-map-view {
  width: 100%;
  min-height: 100vh;
  background: #f8f9fa;
  padding-top: 2rem;
  padding-bottom: 3rem;
  position: relative;
  overflow-x: hidden;
}

/* 지역 선택 사이드바 */
.region-sidebar {
  position: fixed;
  left: 0;
  top: 80px;
  bottom: 0;
  width: 320px;
  background: white;
  box-shadow: 2px 0 10px rgba(0, 0, 0, 0.1);
  z-index: 2000;
  transition: transform 0.3s ease;
  overflow-y: auto;
}

.region-sidebar.collapsed {
  transform: translateX(-270px);
}

.sidebar-header {
  padding: 1.5rem;
  border-bottom: 2px solid #f0f0f0;
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.sidebar-header h5 {
  color: white;
}

.sidebar-header .btn-link {
  color: white;
  text-decoration: none;
}

.sidebar-content {
  padding: 1.5rem;
}

.sidebar-collapsed-content {
  padding: 1rem;
  text-align: center;
}

.region-section {
  margin-bottom: 1.5rem;
}

.region-section label {
  margin-bottom: 0.5rem;
  font-size: 0.9rem;
}

.form-select {
  border-radius: 8px;
}

.quick-search {
  margin-top: 1rem;
}

/* 사이드바 스크롤바 */
.region-sidebar::-webkit-scrollbar {
  width: 6px;
}

.region-sidebar::-webkit-scrollbar-track {
  background: #f1f1f1;
}

.region-sidebar::-webkit-scrollbar-thumb {
  background: #888;
  border-radius: 3px;
}

.region-sidebar::-webkit-scrollbar-thumb:hover {
  background: #555;
}

/* 컨테이너 조정 (사이드바 공간 확보) */
.job-center-map-view .container {
  margin-left: 340px;
  max-width: calc(100% - 360px);
  transition: margin-left 0.3s ease, max-width 0.3s ease;
  overflow-x: hidden;
}

.region-sidebar.collapsed ~ .container {
  margin-left: 70px;
  max-width: calc(100% - 90px);
}

/* Row 가로 스크롤 방지 */
.job-center-map-view .row {
  margin-left: 0;
  margin-right: 0;
  overflow-x: hidden;
}

.job-center-map-view .row > * {
  padding-left: calc(var(--bs-gutter-x) * 0.5);
  padding-right: calc(var(--bs-gutter-x) * 0.5);
}

.map-wrapper {
  position: relative;
  border-radius: 15px;
  overflow: hidden;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  margin-bottom: 2rem;
}

.control-panel {
  position: absolute;
  top: 20px;
  left: 50%;
  transform: translateX(-50%);
  z-index: 1000;
  background: white;
  padding: 12px 20px;
  border-radius: 50px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.12);
  animation: slideDown 0.4s ease-out;
}

@keyframes slideDown {
  from {
    transform: translateX(-50%) translateY(-20px);
    opacity: 0;
  }
  to {
    transform: translateX(-50%) translateY(0);
    opacity: 1;
  }
}

.location-modal {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.6);
  backdrop-filter: blur(4px);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 3000;
  animation: fadeIn 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}

@keyframes fadeIn {
  from {
    opacity: 0;
    backdrop-filter: blur(0px);
  }
  to {
    opacity: 1;
    backdrop-filter: blur(4px);
  }
}

.kakao-map {
  width: 100%;
  height: 60vh;
  min-height: 500px;
}

.info-item {
  transition: transform 0.2s ease;
}

.info-item:hover {
  transform: translateX(5px);
}

.list-group-item {
  border-left: 4px solid transparent;
  transition: all 0.3s ease;
}

.list-group-item:hover {
  border-left-color: var(--bs-primary);
  background-color: #f8f9fa;
  transform: translateX(5px);
}

.list-group-item.active {
  border-left-color: var(--bs-primary);
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.list-group-item.active .badge {
  background: rgba(255, 255, 255, 0.3) !important;
  color: white !important;
}

.list-group-item.active .text-muted {
  color: rgba(255, 255, 255, 0.8) !important;
}

.card {
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.loading-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(8px);
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  z-index: 4000;
}

.btn {
  transition: all 0.3s ease;
}

.btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.badge {
  font-weight: 600;
  padding: 0.4em 0.8em;
}

/* 모달 애니메이션 */
.modal-dialog {
  animation: modalSlideIn 0.25s cubic-bezier(0.4, 0, 0.2, 1);
}

.modal-content {
  background: white;
  border-radius: 20px;
  overflow: hidden;
}

.modal-header {
  background: white;
  padding: 1.5rem 2rem;
}

.modal-body {
  background: white;
  padding: 2rem;
}

@keyframes modalSlideIn {
  from {
    transform: scale(0.9) translateY(-20px);
    opacity: 0;
  }
  to {
    transform: scale(1) translateY(0);
    opacity: 1;
  }
}

/* 카드 헤더 그라데이션 */
.card-header.bg-primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
}

/* 반응형 디자인 */
@media (max-width: 991px) {
  .kakao-map {
    height: 50vh;
    min-height: 400px;
  }

  .job-center-map-view .container {
    margin-left: 70px;
    max-width: calc(100% - 90px);
  }

  .region-sidebar {
    transform: translateX(-270px);
  }

  .region-sidebar:not(.collapsed) {
    transform: translateX(0);
    width: 280px;
  }
}

@media (max-width: 768px) {
  .control-panel {
    top: 10px;
    left: 10px;
    right: 10px;
    transform: none;
    padding: 10px 15px;
    border-radius: 15px;
  }

  .kakao-map {
    height: 40vh;
    min-height: 300px;
  }

  .btn:hover {
    transform: none;
  }

  .list-group-item:hover {
    transform: none;
  }

  .job-center-map-view .container {
    margin-left: 0;
    max-width: 100%;
    padding-top: 60px;
    padding-left: 15px;
    padding-right: 15px;
  }

  .job-center-map-view .row {
    margin-left: -10px;
    margin-right: -10px;
  }

  .job-center-map-view .row > * {
    padding-left: 10px;
    padding-right: 10px;
  }

  .region-sidebar {
    top: 60px;
    width: 100%;
    max-width: 300px;
    transform: translateX(-100%);
  }

  .region-sidebar:not(.collapsed) {
    transform: translateX(0);
  }

  .region-sidebar.collapsed {
    transform: translateX(-100%);
  }

  .region-sidebar.collapsed ~ .container {
    margin-left: 0;
    max-width: 100%;
  }
}

/* 스크롤바 커스터마이징 */
.list-group {
  max-height: 600px;
  overflow-y: auto;
}

.list-group::-webkit-scrollbar {
  width: 8px;
}

.list-group::-webkit-scrollbar-track {
  background: #f1f1f1;
  border-radius: 10px;
}

.list-group::-webkit-scrollbar-thumb {
  background: #888;
  border-radius: 10px;
}

.list-group::-webkit-scrollbar-thumb:hover {
  background: #555;
}
</style>
