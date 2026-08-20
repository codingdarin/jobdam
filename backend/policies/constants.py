"""
정책 앱 상수 정의
"""

# 태그 매핑 (한글명 -> 영어 코드)
TARGET_TAG_NAMES = {
    'neet': 'NEET',
    'disabled': '장애인',
    'low_income': '저소득층',
    'senior': '어르신',
    'career_break': '경력단절',
}

# 태그 매핑 (영어 코드 -> 한글명) - 역매핑
TAG_TO_KOREAN = {
    'NEET': 'neet',
    '장애인': 'disabled',
    '저소득층': 'low_income',
    '어르신': 'senior',
    '경력단절': 'career_break',
}

# AI 추천 관련 설정
AI_RECOMMENDATION_SETTINGS = {
    'MAX_CANDIDATES': 20,  # 최대 후보 정책 수
    'MAX_RESULTS': 10,  # 최종 추천 결과 수
    'FALLBACK_COUNT': 10,  # Fallback 시 반환할 개수
}

# Haversine 거리 계산 상수
EARTH_RADIUS_KM = 6371  # 지구 반지름 (km)
