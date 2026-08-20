"""
계정 앱 상수 정의
"""

# 경험치 보상 값
EXPERIENCE_REWARDS = {
    'SIGNUP': 10,  # 회원가입
    'PROFILE_UPDATE': 5,  # 프로필 업데이트
    'POST_CREATE': 10,  # 게시글 작성
    'COMMENT_CREATE': 5,  # 댓글 작성
    'POLICY_BOOKMARK': 3,  # 정책 북마크
    'REVIEW_CREATE': 15,  # 후기 작성
    'EMPLOYMENT_SUCCESS': 100,  # 취업 성공
    'REVIEW_LIKE': 2,  # 후기 좋아요
}

# 망치 레벨 기준
HAMMER_LEVEL_THRESHOLDS = {
    1: 0,      # 레벨 1: 0 XP
    2: 50,     # 레벨 2: 50 XP
    3: 150,    # 레벨 3: 150 XP
    4: 300,    # 레벨 4: 300 XP
    5: 500,    # 레벨 5: 500 XP
    6: 800,    # 레벨 6: 800 XP
    7: 1200,   # 레벨 7: 1200 XP
    8: 1700,   # 레벨 8: 1700 XP
    9: 2300,   # 레벨 9: 2300 XP
    10: 3000,  # 레벨 10: 3000 XP
}

# 배지 타입
BADGE_TYPES = {
    'FIRST_POST': '첫 게시글',
    'FIRST_BOOKMARK': '첫 북마크',
    'LEVEL_5': '레벨 5 달성',
    'LEVEL_10': '레벨 10 달성',
    'EMPLOYMENT': '취업 성공',
}
