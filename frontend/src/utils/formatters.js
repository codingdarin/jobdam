/**
 * 공통 포맷팅 유틸리티 함수
 */

/**
 * 날짜를 한국어 형식으로 포맷팅
 * @param {string|Date} dateString - 날짜 문자열 또는 Date 객체
 * @returns {string} - "2025년 1월 15일" 형식의 문자열
 */
export const formatDate = (dateString) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleDateString('ko-KR', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}

/**
 * 나이 범위를 표시 문자열로 변환
 * @param {number|null} ageMin - 최소 나이
 * @param {number|null} ageMax - 최대 나이
 * @returns {string} - "20-30세", "20세 이상", "무관" 등
 */
export const formatAgeRange = (ageMin, ageMax) => {
  if (ageMin && ageMax) {
    return `${ageMin}-${ageMax}세`
  } else if (ageMin) {
    return `${ageMin}세 이상`
  } else if (ageMax) {
    return `${ageMax}세 이하`
  }
  return '무관'
}

/**
 * 지역명을 표시 형식으로 변환
 * @param {string} region - 지역명 ("서울특별시,경기도,인천광역시" 형식)
 * @returns {string} - "서울, 경기", "전국", "공고 확인" 등
 */
export const formatRegion = (region) => {
  // 지역 정보가 없으면 공고 확인
  if (!region || region.trim() === '') {
    return '공고 확인'
  }

  // 콤마로 구분된 지역이 3개 이상이면 전국으로 표시
  const regions = region.split(',').map(r => r.trim()).filter(r => r)

  if (regions.length >= 3) {
    return '전국'
  }

  // 1~2개 지역이면 그대로 표시 (시도명만 축약)
  const shortRegions = regions.map(r => {
    return r.replace('특별시', '').replace('광역시', '').replace('특별자치시', '').replace('특별자치도', '도')
  })

  return shortRegions.join(', ')
}

/**
 * 학력을 표시 문자열로 변환
 * @param {string} education - 학력 코드 (none, high, college, university)
 * @returns {string} - "학력무관", "고졸", "전문대졸", "대졸 이상"
 */
export const formatEducation = (education) => {
  const educationMap = {
    'none': '학력무관',
    'high': '고졸',
    'college': '전문대졸',
    'university': '대졸 이상'
  }
  return educationMap[education] || education || '무관'
}

/**
 * 마감일 표시 (없으면 "공고 확인")
 * @param {string|Date} deadline - 마감일
 * @returns {string} - "2025년 1월 15일" 또는 "공고 확인"
 */
export const formatDeadline = (deadline) => {
  if (!deadline) {
    return '공고 확인'
  }
  return formatDate(deadline)
}
