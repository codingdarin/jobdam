import api from './index'

/**
 * 취업지원센터 API
 */

// 전체 취업지원센터 목록 조회
export const getAllJobCenters = () => {
  return api.get('/policies/job-centers/')
}

// 근처 취업지원센터 검색
export const getNearbyJobCenters = (lat, lng, radius = 5000) => {
  return api.get('/policies/job-centers/nearby/', {
    params: { lat, lng, radius }
  })
}

// 취업지원센터 상세 조회
export const getJobCenterDetail = (centerId) => {
  return api.get(`/policies/job-centers/${centerId}/`)
}

// Kakao Mobility API - 경로 찾기 (백엔드 프록시 사용)
export const getRoute = (originLat, originLng, destLat, destLng) => {
  return api.get('/policies/job-centers/route/', {
    params: {
      origin_lat: originLat,
      origin_lng: originLng,
      dest_lat: destLat,
      dest_lng: destLng
    }
  })
}
