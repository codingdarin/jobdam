# JobDam API 명세서

## 인증 방식
- Token Authentication (DRF Token)
- Header: `Authorization: Token {token}`

---

## 1. 인증 (Authentication)

### 1.1 회원가입

```
POST /api/accounts/signup/
```

**Request Body:**

```json
{
  "username": "string",
  "email": "string",
  "password": "string",
  "password2": "string",
  "birth_year": 2000,
  "region": "서울특별시",
  "education": "university",
  "is_neet": false,
  "is_disabled": false,
  "is_low_income": true,
  "is_career_break": false,
  "interests": ["IT", "서비스"]
}
```

**Response (201):**

```json
{
  "user": {
    "id": 1,
    "username": "user1",
    "email": "user@example.com"
  },
  "token": "abc123..."
}
```

---

### 1.2 로그인

```
POST /api/accounts/login/
```

**Request Body:**

```json
{
  "username": "string",
  "password": "string"
}
```

**Response (200):**

```json
{
  "token": "abc123...",
  "user": {
    "id": 1,
    "username": "user1",
    "email": "user@example.com"
  }
}
```

---

### 1.3 로그아웃

```
POST /api/accounts/logout/
[Token Required]
```

**Response (200):**

```json
{
  "message": "로그아웃되었습니다."
}
```

---

### 1.4 프로필 조회

```
GET /api/accounts/profile/
[Token Required]
```

**Response (200):**

```json
{
  "id": 1,
  "username": "user1",
  "email": "user@example.com",
  "birth_year": 2000,
  "age": 25,
  "region": "서울특별시",
  "education": "university",
  "is_neet": false,
  "is_disabled": false,
  "is_low_income": true,
  "is_career_break": false,
  "interests": ["IT", "서비스"],
  "target_tags": ["low_income"],
  "hammer_level": 3,
  "experience": 450,
  "is_employed": false,
  "created_at": "2025-01-01T00:00:00Z",
  "updated_at": "2025-01-15T12:30:00Z"
}
```

---

### 1.5 프로필 수정

```
PUT /api/accounts/profile/
PATCH /api/accounts/profile/
[Token Required]
```

**Request Body:** (수정할 필드만)

```json
{
  "region": "경기도",
  "education": "university",
  "is_employed": true
}
```

---

### 1.6 취업 성공 신고

```
POST /api/accounts/employment/
[Token Required]
```

**Response (200):**

```json
{
  "message": "취업 축하합니다!",
  "is_employed": true,
  "experience_gained": 100
}
```

---

### 1.7 온보딩 완료

```
POST /api/accounts/onboarding/
[Token Required]
```

**Response (200):**

```json
{
  "message": "온보딩이 완료되었습니다.",
  "onboarding_completed": true
}
```

---

### 1.8 회원 탈퇴

```
DELETE /api/accounts/delete/
[Token Required]
```

**Request Body:** (일반 회원가입 사용자만)

```json
{
  "password": "현재 비밀번호"
}
```

**Response (204):** No Content

**Response (400):** (비밀번호 불일치)

```json
{
  "error": "비밀번호가 일치하지 않습니다."
}
```

**주요 기능:**
- 소셜 로그인 사용자는 비밀번호 없이 탈퇴 가능
- 일반 회원가입 사용자는 비밀번호 확인 필요
- 탈퇴 시 관련 데이터 모두 삭제 (CASCADE)

---

### 1.9 사용자 상세 조회 (커뮤니티용)

```
GET /api/accounts/users/{id}/
```

**Response (200):**

```json
{
  "id": 1,
  "username": "user1",
  "hammer_level": 3,
  "is_employed": false,
  "created_at": "2025-01-01T00:00:00Z"
}
```

---

## 2. 정책 (Policies)

### 2.1 정책 목록 조회

```
GET /api/policies/
```

**Query Parameters:**

- `policy_type`: policy | job
- `category`: employment | startup | training | job
- `region`: 지역명 (서울특별시, 경기도 등)
- `age`: 나이 (필터링)
- `education`: none | high | college | university
- `target_tag`: neet | disabled | low_income | career_break
- `status`: upcoming | ongoing | closed
- `search`: 검색어 (제목, 내용, 기관명)
- `ordering`: -created_at | view_count | application_end
- `page`: 페이지 번호
- `page_size`: 페이지당 항목 수 (기본 20, 최대 100)

**Response (200):**

```json
{
  "count": 100,
  "next": "http://localhost:8000/api/policies/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "청년취업성공패키지",
      "organization": "고용노동부",
      "policy_type": "policy",
      "category": "employment",
      "region": "서울특별시,경기도,인천광역시",
      "age_min": 18,
      "age_max": 34,
      "application_end": "2025-12-31",
      "status": "ongoing",
      "days_remaining": 7,
      "view_count": 150,
      "created_at": "2025-01-01T00:00:00Z"
    }
  ]
}
```

---

### 2.2 정책 상세 조회

```
GET /api/policies/{id}/
```

**Response (200):**

```json
{
  "id": 1,
  "title": "청년취업성공패키지",
  "content": "청년들의 취업을 지원하는 종합 프로그램...",
  "organization": "고용노동부",
  "policy_type": "policy",
  "category": "employment",
  "region": "서울특별시,경기도,인천광역시",
  "age_min": 18,
  "age_max": 34,
  "education": "none",
  "career": "none",
  "salary": null,
  "support_detail": "취업 상담, 직업훈련, 취업알선 등 종합 지원",
  "recruitment_count": null,
  "application_start": "2025-01-01",
  "application_end": "2025-12-31",
  "target_tags": "neet,low_income",
  "source_url": "https://...",
  "view_count": 151,
  "status": "ongoing",
  "days_remaining": 7,
  "is_bookmarked": false,
  "review_count": 5,
  "average_rating": 4.2,
  "reviews": [
    {
      "id": 1,
      "policy": 1,
      "user": {
        "id": 2,
        "username": "user2",
        "hammer_level": 3
      },
      "rating": 5,
      "content": "정말 도움이 되었습니다!",
      "is_author": false,
      "created_at": "2025-01-10T10:00:00Z",
      "updated_at": "2025-01-10T10:00:00Z"
    }
  ],
  "created_at": "2025-01-01T00:00:00Z",
  "updated_at": "2025-01-05T14:20:00Z"
}
```

---

### 2.3 추천 정책 조회 (규칙 기반)

```
GET /api/policies/recommend/
[Token Required]
```

사용자 프로필 기반 규칙 기반 추천:
- 지역, 나이, 학력, 취약계층 태그 매칭
- 진행 중인 정책만
- 북마크하지 않은 정책

**Response (200):**

```json
{
  "count": 10,
  "results": [
    {
      "id": 1,
      "title": "청년취업성공패키지",
      "organization": "고용노동부",
      "policy_type": "policy",
      "category": "employment",
      "region": "서울특별시,경기도",
      "age_min": 18,
      "age_max": 34,
      "target_tags": "neet,low_income",
      "application_end": "2025-12-31",
      "status": "ongoing",
      "days_remaining": 7,
      "reason": "거주지역(서울특별시)과 일치 / 대상 조건(저소득층)에 해당 / 학력 조건 충족"
    }
  ]
}
```

---

### 2.4 추천 정책 조회 (AI 기반)

```
GET /api/policies/ai-recommend/
[Token Required]
```

GPT-5-nano를 활용한 AI 기반 정책 추천:
- 규칙 기반 필터링으로 후보 정책 추출 (최대 20개)
- AI가 사용자 프로필을 분석하여 상위 5개 추천
- AI 실패 시 자동으로 규칙 기반으로 폴백
- 추천 이유를 자연어로 제공

**Response (200):**

```json
{
  "count": 5,
  "ai_powered": true,
  "results": [
    {
      "id": 123,
      "title": "청년 일자리 도약 장려금",
      "organization": "고용노동부",
      "policy_type": "policy",
      "category": "employment",
      "region": "서울특별시,경기도",
      "age_min": 18,
      "age_max": 34,
      "target_tags": "neet,low_income",
      "application_end": "2025-12-31",
      "status": "ongoing",
      "days_remaining": 7,
      "reason": "서울 거주 청년으로 저소득층 대상 일자리 지원 정책에 가장 적합"
    }
  ]
}
```

**Response (200):** (AI 실패 시 규칙 기반 폴백)

```json
{
  "count": 5,
  "ai_powered": false,
  "results": [
    {
      "id": 123,
      "title": "청년 일자리 도약 장려금",
      "organization": "고용노동부",
      "policy_type": "policy",
      "category": "employment",
      "region": "서울특별시,경기도",
      "age_min": 18,
      "age_max": 34,
      "target_tags": "neet,low_income",
      "application_end": "2025-12-31",
      "status": "ongoing",
      "days_remaining": 7,
      "reason": "거주지역(서울특별시)과 일치 / 대상 조건(저소득층)에 해당"
    }
  ]
}
```

**주요 차이점:**
- `ai_powered`: AI 추천 성공 여부 (true/false)
- `reason`: AI 사용 시 자연어 추천 이유, 규칙 기반은 조건 매칭 설명
- 최대 결과 개수: AI는 5개, 규칙 기반은 10개

**환경 변수:**
- `GMS_API_KEY`: SSAFY GMS API 키 (필수)

---

## 3. 북마크 (Bookmarks)

### 3.1 북마크 추가

```
POST /api/policies/{policy_id}/bookmark/
[Token Required]
```

**Response (201):**

```json
{
  "message": "북마크되었습니다."
}
```

**Response (200):** (이미 북마크된 경우)

```json
{
  "message": "이미 북마크된 정책입니다."
}
```

---

### 3.2 북마크 취소

```
DELETE /api/policies/{policy_id}/bookmark/
[Token Required]
```

**Response (204):**

```json
{
  "message": "북마크가 취소되었습니다."
}
```

---

### 3.3 내 북마크 목록

```
GET /api/policies/bookmarks/
[Token Required]
```

**Response (200):**

```json
{
  "count": 5,
  "results": [
    {
      "id": 1,
      "policy": 10,
      "policy_info": {
        "id": 10,
        "title": "청년창업지원금",
        "organization": "중소벤처기업부",
        "policy_type": "policy",
        "category": "startup",
        "region": "전국",
        "age_min": 20,
        "age_max": 39,
        "application_end": "2025-12-31",
        "status": "ongoing",
        "days_remaining": 30,
        "view_count": 200,
        "created_at": "2025-01-01T00:00:00Z"
      },
      "created_at": "2025-01-15T12:00:00Z"
    }
  ]
}
```

---


## 4. 취업지원기관 (Job Support Centers)

### 4.1 전체 목록 조회

```
GET /api/policies/job-centers/
```

**Response (200):**

```json
{
  "count": 25,
  "results": [
    {
      "id": 1,
      "name": "경기도 일자리재단",
      "address": "경기도 수원시 영통구 도청로 30",
      "latitude": 37.2890773,
      "longitude": 127.0535953,
      "phone": "031-123-4567",
      "description": "경기도 청년 취업 지원 기관",
      "distance": null
    }
  ]
}
```

---

### 4.2 근처 취업지원기관 검색

```
GET /api/policies/job-centers/nearby/?lat=37.5&lng=127.0&radius=5000
```

**Query Parameters:**
- `lat`: 위도 (필수)
- `lng`: 경도 (필수)
- `radius`: 검색 반경 (미터, 기본값: 5000)

**Response (200):**

```json
{
  "count": 5,
  "user_location": {
    "latitude": 37.5,
    "longitude": 127.0
  },
  "radius": 5000,
  "results": [
    {
      "id": 1,
      "name": "강남구 청년일자리센터",
      "address": "서울특별시 강남구 테헤란로 123",
      "latitude": 37.5012743,
      "longitude": 127.039585,
      "phone": "02-1234-5678",
      "description": "강남구 청년 취업 지원 센터",
      "distance": 1234.56
    }
  ]
}
```

**주요 기능:**
- Haversine formula로 정확한 거리 계산
- 거리순 정렬
- `distance` 필드: 사용자 위치로부터의 거리 (미터)

---

### 4.3 상세 조회

```
GET /api/policies/job-centers/{center_id}/
```

**Response (200):**

```json
{
  "id": 1,
  "name": "강남구 청년일자리센터",
  "address": "서울특별시 강남구 테헤란로 123",
  "latitude": 37.5012743,
  "longitude": 127.039585,
  "phone": "02-1234-5678",
  "description": "강남구 청년 취업 지원 센터",
  "distance": null
}
```

---

### 4.4 경로 찾기

```
GET /api/policies/job-centers/route/?origin_lat=37.5&origin_lng=127.0&dest_lat=37.501&dest_lng=127.04
```

**Query Parameters:**
- `origin_lat`: 출발지 위도 (필수)
- `origin_lng`: 출발지 경도 (필수)
- `dest_lat`: 도착지 위도 (필수)
- `dest_lng`: 도착지 경도 (필수)

**Response (200):**

```json
{
  "origin": {
    "latitude": 37.5,
    "longitude": 127.0
  },
  "destination": {
    "latitude": 37.501,
    "longitude": 127.04
  },
  "route": {
    "distance": 3450,
    "duration": 720,
    "path": [
      {"lat": 37.5, "lng": 127.0},
      {"lat": 37.5005, "lng": 127.02},
      {"lat": 37.501, "lng": 127.04}
    ]
  }
}
```

**주요 기능:**
- Kakao Directions API 연동
- 도보 경로 안내
- `distance`: 거리 (미터)
- `duration`: 소요 시간 (초)
- `path`: 경로 좌표 배열

---

## 5. 채용공고 (Jobs)

### 5.1 채용공고 목록 조회

```
GET /api/policies/jobs/
```

**Query Parameters:**

- `api_source`: 데이터 출처 (pwd: 장애인고용공단, silver: 노인인력개발원)
- `employment_type`: 고용형태 (상용직, 계약직 등)
- `entry_type`: 신입/경력/무관
- `region`: 지역 필터 (예: 서울, 경기)
- `search`: 검색어 (회사명, 직종명)
- `ordering`: -posted_date | -created_at | view_count
- `page`: 페이지 번호
- `page_size`: 페이지당 항목 수 (기본 20, 최대 100)

**Response (200):**

```json
{
  "count": 50,
  "next": "http://localhost:8000/api/policies/jobs/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "company_name": "ABC 주식회사",
      "job_title": "사무보조",
      "employment_type": "상용직",
      "entry_type": "무관",
      "salary": "월 2,500,000원",
      "salary_type": "월급",
      "address": "서울특별시 강남구...",
      "posted_date": "2025-01-15",
      "view_count": 50,
      "created_at": "2025-01-15T10:00:00Z"
    }
  ]
}
```

---

### 5.2 채용공고 상세 조회

```
GET /api/policies/jobs/{id}/
```

**Response (200):**

```json
{
  "id": 1,
  "company_name": "ABC 주식회사",
  "job_title": "사무보조",
  "employment_type": "상용직",
  "entry_type": "무관",
  "required_career": "무관",
  "required_education": "고졸 이상",
  "salary": "월 2,500,000원",
  "salary_type": "월급",
  "contact": "02-1234-5678",
  "address": "서울특별시 강남구 테헤란로 123",
  "recruitment_period": "2025-01-15 ~ 2025-02-15",
  "registration_agency": "장애인고용공단",
  "posted_date": "2025-01-15",
  "registered_date": "2025-01-15",
  "view_count": 51,
  "is_bookmarked": false,
  "created_at": "2025-01-15T10:00:00Z",
  "updated_at": "2025-01-15T10:00:00Z"
}
```

---

### 5.3 채용공고 추천 (규칙 기반)

```
GET /api/policies/jobs/recommend/
[Token Required]
```

사용자 프로필 기반 규칙 기반 추천:
- 지역, 학력 조건 매칭
- 북마크하지 않은 공고

**Response (200):**

```json
{
  "count": 10,
  "results": [
    {
      "id": 1,
      "company_name": "ABC 주식회사",
      "job_title": "사무보조",
      "employment_type": "상용직",
      "salary": "월 2,500,000원",
      "address": "서울특별시 강남구...",
      "posted_date": "2025-01-15",
      "reason": "거주지역(서울특별시)과 일치 / 학력 조건 충족"
    }
  ]
}
```

---

### 5.4 채용공고 추천 (AI 기반)

```
GET /api/policies/jobs/ai-recommend/
[Token Required]
```

GPT-5-nano를 활용한 AI 기반 채용공고 추천:
- 사용자 프로필 및 자기소개(bio) 분석
- 상위 5개 추천
- AI 실패 시 규칙 기반으로 폴백

**Response (200):**

```json
{
  "count": 5,
  "ai_powered": true,
  "results": [
    {
      "id": 1,
      "company_name": "ABC 주식회사",
      "job_title": "사무보조",
      "employment_type": "상용직",
      "salary": "월 2,500,000원",
      "address": "서울특별시 강남구...",
      "posted_date": "2025-01-15",
      "reason": "사무 경험을 원하시는 것으로 파악되어 사무보조 직종을 추천드립니다"
    }
  ]
}
```

---

### 5.5 채용공고 북마크 추가/취소

```
POST /api/policies/jobs/{job_id}/bookmark/
DELETE /api/policies/jobs/{job_id}/bookmark/
[Token Required]
```

**POST Response (201):**

```json
{
  "message": "북마크되었습니다."
}
```

**DELETE Response (204):**

```json
{
  "message": "북마크가 취소되었습니다."
}
```

---

### 5.6 채용공고 북마크 목록

```
GET /api/policies/job-bookmarks/
[Token Required]
```

**Response (200):**

```json
{
  "count": 3,
  "results": [
    {
      "id": 1,
      "job": {
        "id": 10,
        "company_name": "ABC 주식회사",
        "job_title": "사무보조",
        "employment_type": "상용직",
        "salary": "월 2,500,000원",
        "address": "서울특별시 강남구...",
        "posted_date": "2025-01-15",
        "view_count": 50
      },
      "created_at": "2025-01-20T12:00:00Z"
    }
  ]
}
```

---

## 6. 후기 (Reviews)

### 6.1 후기 목록 (특정 정책)

```
GET /api/policies/{policy_id}/reviews/
```

**Response (200):**

```json
{
  "count": 5,
  "average_rating": 4.2,
  "results": [
    {
      "id": 1,
      "policy": 1,
      "user": {
        "id": 2,
        "username": "user2",
        "hammer_level": 3
      },
      "rating": 5,
      "content": "정말 도움이 되었습니다!",
      "is_author": false,
      "created_at": "2025-01-10T10:00:00Z",
      "updated_at": "2025-01-10T10:00:00Z"
    }
  ]
}
```

---

### 6.2 후기 작성

```
POST /api/policies/{policy_id}/reviews/
[Token Required]
```

**Request Body:**

```json
{
  "rating": 5,
  "content": "정말 도움이 되었습니다!"
}
```

**Response (201):**

```json
{
  "id": 1,
  "policy": 1,
  "user": {
    "id": 1,
    "username": "user1",
    "hammer_level": 3
  },
  "rating": 5,
  "content": "정말 도움이 되었습니다!",
  "is_author": true,
  "like_count": 0,
  "is_liked": false,
  "created_at": "2025-01-15T14:30:00Z",
  "updated_at": "2025-01-15T14:30:00Z"
}
```

**Response (400):** (중복 작성 시)

```json
{
  "error": "이미 이 정책에 후기를 작성하셨습니다."
}
```

**Note:** 한 사용자는 한 정책에 하나의 후기만 작성 가능 (중복 방지)

---

### 6.3 후기 수정

```
PUT /api/policies/reviews/{review_id}/
PATCH /api/policies/reviews/{review_id}/
[Token Required, Author Only]
```

**Request Body:**

```json
{
  "rating": 4,
  "content": "수정된 후기 내용"
}
```

**Response (200):**

```json
{
  "id": 1,
  "policy": 1,
  "user": {
    "id": 1,
    "username": "user1",
    "hammer_level": 3
  },
  "rating": 4,
  "content": "수정된 후기 내용",
  "is_author": true,
  "created_at": "2025-01-15T14:30:00Z",
  "updated_at": "2025-01-15T15:00:00Z"
}
```

---

### 6.4 후기 삭제

```
DELETE /api/policies/reviews/{review_id}/
[Token Required, Author Only]
```

**Response (204):** No Content

---

### 6.5 후기 '도움이 돼요' 토글

```
POST /api/policies/reviews/{review_id}/like/
[Token Required]
```

이미 '도움이 돼요'를 눌렀으면 취소, 아니면 추가

**Response (200):**

```json
{
  "message": "도움이 돼요를 눌렀습니다.",
  "is_liked": true,
  "like_count": 5
}
```

**Response (200):** (취소 시)

```json
{
  "message": "도움이 돼요를 취소했습니다.",
  "is_liked": false,
  "like_count": 4
}
```

**주요 기능:**
- 토글 방식: 한 번 더 누르면 취소
- 중복 방지: 한 사용자는 한 후기에 한 번만 좋아요 가능
- 실시간 카운트 반환
- 새로고침 시에도 상태 유지 (DB 저장)

---

## 7. 커뮤니티 (Community)

### 7.1 게시글 목록

```
GET /api/community/posts/
```

**Query Parameters:**

- `category`: success | question | info
- `search`: 검색어 (제목, 내용, 작성자)
- `ordering`: -created_at | view_count | comment_count

**Response (200):**

```json
{
  "count": 50,
  "next": "http://localhost:8000/api/community/posts/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "취업 성공 후기",
      "category": "success",
      "user": {
        "id": 1,
        "username": "user1",
        "hammer_level": 3
      },
      "view_count": 150,
      "comment_count": 5,
      "created_at": "2025-01-15T10:00:00Z"
    }
  ]
}
```

---

### 7.2 게시글 상세

```
GET /api/community/posts/{id}/
```

**Response (200):**

```json
{
  "id": 1,
  "title": "취업 성공 후기",
  "content": "드디어 취업에 성공했습니다!",
  "category": "success",
  "image": "http://localhost:8000/media/posts/image.jpg",
  "user": {
    "id": 1,
    "username": "user1",
    "hammer_level": 3,
    "is_employed": true
  },
  "is_author": true,
  "view_count": 151,
  "comment_count": 5,
  "comments": [
    {
      "id": 1,
      "post": 1,
      "user": {
        "id": 2,
        "username": "user2",
        "hammer_level": 2
      },
      "content": "축하합니다!",
      "is_author": false,
      "created_at": "2025-01-15T11:00:00Z",
      "updated_at": "2025-01-15T11:00:00Z"
    }
  ],
  "created_at": "2025-01-15T10:00:00Z",
  "updated_at": "2025-01-15T10:00:00Z"
}
```

---

### 7.3 게시글 작성

```
POST /api/community/posts/create/
[Token Required]
Content-Type: multipart/form-data
```

**Request Body:**

```
title: string (required)
content: string (required)
category: string (required) - success | question | info
image: file (optional)
```

**Response (201):**

```json
{
  "id": 1,
  "title": "취업 성공 후기",
  "content": "드디어 취업에 성공했습니다!",
  "category": "success",
  "image": "http://localhost:8000/media/posts/image.jpg",
  "user": {
    "id": 1,
    "username": "user1",
    "hammer_level": 3,
    "is_employed": true
  },
  "is_author": true,
  "view_count": 0,
  "comment_count": 0,
  "comments": [],
  "created_at": "2025-01-15T10:00:00Z",
  "updated_at": "2025-01-15T10:00:00Z"
}
```

---

### 7.4 게시글 수정/삭제 (actions 엔드포인트)

```
PUT /api/community/posts/{post_id}/actions/
PATCH /api/community/posts/{post_id}/actions/
DELETE /api/community/posts/{post_id}/actions/
[Token Required, Author Only]
```

**PUT/PATCH Request Body:**

```json
{
  "title": "수정된 제목",
  "content": "수정된 내용",
  "category": "success"
}
```

**PUT/PATCH Response (200):**

```json
{
  "id": 1,
  "title": "수정된 제목",
  "content": "수정된 내용",
  "category": "success",
  "user": {
    "id": 1,
    "username": "user1",
    "hammer_level": 3,
    "is_employed": true
  },
  "is_author": true,
  "view_count": 150,
  "comment_count": 5,
  "created_at": "2025-01-15T10:00:00Z",
  "updated_at": "2025-01-15T14:00:00Z"
}
```

**DELETE Response (204):** No Content

---

### 7.5 댓글 목록 (특정 게시글)

```
GET /api/community/posts/{post_id}/comments/
```

**Response (200):**

```json
{
  "count": 5,
  "results": [
    {
      "id": 1,
      "post": 1,
      "user": {
        "id": 2,
        "username": "user2",
        "hammer_level": 2
      },
      "content": "축하합니다!",
      "is_author": false,
      "created_at": "2025-01-15T11:00:00Z",
      "updated_at": "2025-01-15T11:00:00Z"
    }
  ]
}
```

---

### 7.6 댓글 작성

```
POST /api/community/posts/{post_id}/comments/create/
[Token Required]
```

**Request Body:**

```json
{
  "content": "축하합니다!"
}
```

**Response (201):**

```json
{
  "id": 1,
  "post": 1,
  "user": {
    "id": 2,
    "username": "user2",
    "hammer_level": 2
  },
  "content": "축하합니다!",
  "is_author": true,
  "created_at": "2025-01-15T11:00:00Z",
  "updated_at": "2025-01-15T11:00:00Z"
}
```

---

### 7.7 댓글 수정

```
PUT /api/community/comments/{comment_id}/
PATCH /api/community/comments/{comment_id}/
[Token Required, Author Only]
```

**Request Body:**

```json
{
  "content": "수정된 댓글 내용"
}
```

---

### 7.8 댓글 삭제

```
DELETE /api/community/comments/{comment_id}/
[Token Required, Author Only]
```

**Response (204):**

```json
{
  "message": "댓글이 삭제되었습니다."
}
```

---

### 7.9 내가 작성한 게시글 목록

```
GET /api/community/my-posts/
[Token Required]
```

**Response (200):**

```json
{
  "count": 3,
  "results": [
    {
      "id": 1,
      "title": "취업 성공 후기",
      "category": "success",
      "user": {
        "id": 1,
        "username": "user1",
        "hammer_level": 3
      },
      "view_count": 150,
      "comment_count": 5,
      "created_at": "2025-01-15T10:00:00Z"
    }
  ]
}
```

---

## HTTP Status Codes

| 코드 | 의미 | 설명 |
|------|------|------|
| 200 | OK | 요청 성공 |
| 201 | Created | 생성 성공 |
| 204 | No Content | 삭제 성공 (응답 본문 없음) |
| 400 | Bad Request | 잘못된 요청 (유효성 검증 실패) |
| 401 | Unauthorized | 인증 필요 (로그인 필요) |
| 403 | Forbidden | 권한 없음 (작성자만 수정/삭제 가능) |
| 404 | Not Found | 리소스를 찾을 수 없음 |
| 500 | Internal Server Error | 서버 에러 |

---

## 주요 변경사항 (최신 업데이트)

### v1.7 (2025-12-26)
- ✅ **채용공고 API 추가**: Job 목록, 상세, 추천(규칙/AI), 북마크 API
- ✅ **회원 탈퇴 API**: 소셜/일반 회원가입 구분하여 탈퇴 처리
- ✅ **User.bio**: 자기소개 필드 (AI 추천 정확도 향상)

### v1.6 (2025-12-24)
- ✅ **후기 '도움이 돼요' 기능**: `/api/policies/reviews/{review_id}/like/` 엔드포인트 추가
- ✅ **후기 응답 필드 추가**: `like_count`, `is_liked` 필드 추가
- ✅ **쿼리 최적화**: annotate + Count로 N+1 문제 해결

### v1.5 (2025-12-24)
- ✅ **온보딩 시스템**: `/api/accounts/onboarding/` 엔드포인트 추가
- ✅ **사용자 상세 조회**: `/api/accounts/users/{id}/` 엔드포인트 추가 (커뮤니티용)
- ✅ **게시글 actions**: `/api/community/posts/{post_id}/actions/` 엔드포인트 추가 (수정/삭제)

### v1.4 (2025-01-23)
- ✅ **취업지원기관 지도 기능 추가**: 경기데이터드림 API 연동
- ✅ **근처 기관 검색**: 위치 기반 검색 및 거리 계산 (Haversine formula)
- ✅ **Kakao Maps 연동 준비**: 주소 → 좌표 변환 (Kakao Local API)

### v1.3 (2025-01-23)
- ✅ **AI 추천 기능 추가**: GPT-5-nano를 활용한 정책 추천 `/api/policies/ai-recommend/`
- ✅ **Fallback 메커니즘**: AI 실패 시 자동으로 규칙 기반 추천으로 전환
- ✅ **ai_powered 필드**: 응답에 AI 추천 여부 표시

### v1.2 (2025-01-15)
- ✅ **후기 중복 작성 방지**: 한 사용자는 한 정책에 하나의 후기만 작성 가능
- ✅ **region 필드 확장**: 콤마로 구분된 여러 지역 저장 (예: "서울특별시,경기도,인천광역시")
- ✅ **정책 상세에 reviews 배열 추가**: 정책 상세 조회 시 모든 후기 포함
- ✅ **is_author 필드 추가**: 후기/댓글에 본인이 작성했는지 여부 표시
- ✅ **게시글 작성 엔드포인트 분리**: `/api/community/posts/create/`
- ✅ **댓글 작성 엔드포인트 분리**: `/api/community/posts/{post_id}/comments/create/`

### v1.1 (2025-01-10)
- ✅ 북마크 기능 추가
- ✅ 후기 시스템 추가
- ✅ 커뮤니티 게시판 추가
- ✅ 사용자 레벨 시스템 (망치 레벨)

---

## 에러 응답 형식

```json
{
  "error": "에러 메시지",
  "detail": "상세 설명 (선택적)"
}
```

또는 필드별 에러:

```json
{
  "username": ["이미 존재하는 사용자명입니다."],
  "email": ["올바른 이메일 주소를 입력하세요."]
}
```
