<div align="center">
  <img src="img/logo.png" alt="JobDam Logo" width="200"/>
</div>

# JobDam (잡담) - 취약계층 취업 정보 추천 및 공유 커뮤니티

> ### **함께 넘는 취업의 벽** - 담벼락에 전단지를 붙이듯 취업 정보를 공유하고, 함께 취업의 벽을 넘는 커뮤니티 플랫폼


### 🛠️ Tech Stack
<div align="center">

#### Frontend
![Vue.js](https://img.shields.io/badge/Vue.js-4FC08D?style=for-the-badge&logo=vue.js&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)
![Pinia](https://img.shields.io/badge/Pinia-FFD859?style=for-the-badge&logo=pinia&logoColor=black)
![Bootstrap](https://img.shields.io/badge/Bootstrap-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)
![Axios](https://img.shields.io/badge/Axios-5A29E4?style=for-the-badge&logo=axios&logoColor=white)

#### Backend
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django_REST-092E20?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Celery](https://img.shields.io/badge/Celery-37814A?style=for-the-badge&logo=celery&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

#### Tools
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=node.js&logoColor=white)

</div>

---

## 📌 프로젝트 개요

**JobDam**은 NEET, 장애인, 저소득층, 경력단절, 어르신 등 취업에 어려움을 겪는 취약계층을 위한 맞춤형 취업 정보 추천 및 공유 플랫폼입니다.

### 주요 기능
- 🔍 **맞춤형 정책 추천**:
  - 규칙 기반 + AI 기반 하이브리드 추천 시스템
  - 사용자 프로필(지역, 학력, 연령, 취약계층)에 최적화
  - 1,600+ 정책 중 나에게 꼭 맞는 정책만

- 💼 **채용공고 통합 제공**:
  - **전체 채용공고**: 모든 채용 정보 한눈에
  - **장애인 채용공고**: 장애인고용공단 API 연동
  - **어르신 채용공고**: 노인인력개발원 API 연동
  - 실시간 자동 업데이트 (Celery 스케줄러)

- 👥 **따뜻한 커뮤니티**:
  - 💡 **팁**: 취업 노하우 공유
  - ❓ **질문**: 궁금한 점 물어보기
  - 🎉 **성공후기**: 취업 성공 스토리
  - 💬 **잡담**: 일상 수다, 응원 메시지

- 🎨 **카툰 스타일 UI**:
  - 압정으로 꽂힌 메모지 디자인
  - 부드러운 색감과 따뜻한 감성
  - 동네 게시판 같은 친근한 느낌

- ⭐ **편의 기능**:
  - 북마크 (정책/채용공고 저장)
  - 경험치 & 망치 레벨 시스템
  - 취업지원센터 지도 검색
  - 카카오 소셜 로그인

- 📱 **완전한 반응형**: 모바일/태블릿/데스크톱 최적화

---

## 📸 주요 화면

<br>
<table border="2">
  <tr>
    <th width="50%">메인 홈 (상단)</th>
    <th width="50%">메인 홈 (하단)</th>
  </tr>
  <tr>
    <td><img src="img/screenshots/mainhome_top.png" alt="메인 홈 상단" /></td>
    <td><img src="img/screenshots/mainhome_bottom.png" alt="메인 홈 하단" /></td>
  </tr>
</table>

<br>
<table border="2">
  <tr>
    <th width="50%">소셜 로그인 (초기)</th>
    <th width="50%">소셜 로그인 (카카오)</th>
  </tr>
  <tr>
    <td><img src="img/screenshots/social_login_1.png" alt="소셜 로그인 초기" /></td>
    <td><img src="img/screenshots/social_login_2.png" alt="소셜 로그인 카카오" /></td>
  </tr>
</table>

<br>
<table border="2">
  <tr>
    <th width="33%">온보딩 (1단계)</th>
    <th width="33%">온보딩 (2단계)</th>
    <th width="33%">온보딩 (3단계)</th>
  </tr>
  <tr>
    <td><img src="img/screenshots/onboarding (1).png" alt="온보딩 1단계" /></td>
    <td><img src="img/screenshots/onboarding (2).png" alt="온보딩 2단계" /></td>
    <td><img src="img/screenshots/onboarding (3).png" alt="온보딩 3단계" /></td>
  </tr>
</table>

<br>
<table border="2">
  <tr>
    <th width="50%">프로필 작성</th>
    <th width="50%">마이페이지</th>
  </tr>
  <tr>
    <td><img src="img/screenshots/signup_with_bio.png" alt="프로필 작성" /></td>
    <td><img src="img/screenshots/mypage.png" alt="마이페이지" /></td>
  </tr>
</table>

<br>
<table border="2">
  <tr>
    <th width="50%">정책 드롭다운 메뉴</th>
    <th width="50%">채용공고 드롭다운 메뉴</th>
  </tr>
  <tr>
    <td><img src="img/screenshots/dropdown_policy.png" alt="정책 드롭다운" /></td>
    <td><img src="img/screenshots/dropdown_job.png" alt="채용공고 드롭다운" /></td>
  </tr>
</table>

<br>
<table border="2">
  <tr>
    <th width="50%">정책 목록</th>
    <th width="50%">커뮤니티</th>
  </tr>
  <tr>
    <td><img src="img/screenshots/policy_list.png" alt="정책 목록" /></td>
    <td><img src="img/screenshots/community.png" alt="커뮤니티" /></td>
  </tr>
</table>

<br>
<table border="2">
  <tr>
    <th width="33%">AI 추천 로딩 (1)</th>
    <th width="33%">AI 추천 로딩 (2)</th>
    <th width="33%">AI 추천 결과</th>
  </tr>
  <tr>
    <td><img src="img/screenshots/ai_policy_recommendation_loding (1).png" alt="AI 추천 로딩 1" /></td>
    <td><img src="img/screenshots/ai_policy_recommendation_loding (2).png" alt="AI 추천 로딩 2" /></td>
    <td><img src="img/screenshots/ai_policy_recommendation_result.png" alt="AI 추천 결과" /></td>
  </tr>
</table>

---

## 👥 팀원

| 이름 | 주요 담당 |
|------|----------|
| **서진** (codingdarin) | • **풀스택 개발 · UI/UX**<br>• **프론트엔드**: Vue 3, Vue Router, Pinia 상태관리<br>• 카툰 스타일 테마, 마이페이지·후기 조회, 반응형 UI 구현<br>• 회원가입·프로필 개선, 네비게이션 및 상호작용 최적화<br>• **백엔드**: Celery·Redis 기반 채용공고 수집 스케줄러, 소셜 로그인 연동<br>• **협업**: API 명세 및 개발 문서 정리 |
| **기남** (kkn98kkn) | • **백엔드**: Django REST API, 데이터베이스 설계<br>• 추천 알고리즘 (AI 기반 정책 추천)<br>• 외부 API 연동 (노인일자리, 장애인일자리)<br>• 북마크, 배지, 페이지네이션 시스템<br>• 커뮤니티 모델 & 로직<br>• **프론트엔드**: 시스템 통합 및 데이터 검증 |

---

## 🛠️ 기술 스택

### Frontend
- **Framework**: Vue 3 (Composition API)
- **Routing**: Vue Router 4
- **State Management**: Pinia
- **HTTP Client**: Axios
- **Styling**: Bootstrap 5, CSS3
- **Build Tool**: Vite
- **Node.js**: 20.19.0 이상

### Backend
- **Framework**: Django 5.2.9
- **API**: Django REST Framework 3.16.1
- **Database**: SQLite3
- **Authentication**: Django-allauth, dj-rest-auth, JWT
- **Task Queue**: Celery + Redis
- **Task Scheduler**: Django-Celery-Beat
- **CORS**: django-cors-headers
- **Python**: 3.9+

### Infrastructure
- **Async Task**: Celery with Redis backend
- **Media Storage**: Pillow
- **API Documentation**: Available at `/api/`

---

## 📂 프로젝트 구조

```
final-pjt/
├── frontend/                 # Vue 3 프론트엔드
│   ├── src/
│   │   ├── views/           # 페이지 컴포넌트
│   │   ├── components/      # 재사용 컴포넌트
│   │   │   ├── common/      # 공통 컴포넌트 (NavBar, Footer)
│   │   │   ├── policy/      # 정책 관련 컴포넌트
│   │   │   ├── job/         # 채용공고 컴포넌트
│   │   │   └── community/   # 커뮤니티 컴포넌트
│   │   ├── api/             # API 통신 모듈
│   │   ├── stores/          # Pinia 상태관리
│   │   ├── router/          # Vue Router 설정
│   │   └── assets/          # 스타일, 이미지
│   └── vite.config.js       # Vite 설정
├── backend/                  # Django 백엔드
│   ├── accounts/            # 사용자 관리
│   │   ├── constants.py     # 경험치, 레벨 상수
│   │   └── fixtures/        # 사용자 더미 데이터
│   ├── policies/            # 정책 데이터 및 추천
│   │   ├── constants.py     # 태그 매핑, AI 설정
│   │   ├── fixtures/        # 정책 더미 데이터
│   │   └── management/      # 커스텀 명령어
│   ├── community/           # 커뮤니티 게시판
│   │   └── fixtures/        # 커뮤니티 더미 데이터
│   │       └── review_posts.json  # 잡담 카테고리 게시글
│   ├── config/              # Django 프로젝트 설정
│   ├── manage.py            # Django 관리 스크립트
│   └── requirements.txt      # Python 패키지 의존성
├── docs/                     # 프로젝트 문서
│   ├── API 명세.md          # REST API 명세
│   ├── ERD 구조.md          # 데이터베이스 스키마
│   ├── 라우팅 설계.js       # 프론트엔드 라우팅 문서
│   └── 발표자료_PPT_내용.md # 프로젝트 발표 자료
└── README.md                 # 통합 README

```

---

## 🚀 빠른 시작

### 필수 요구사항
- Python 3.9+
- Node.js 20.19.0+
- Redis (선택사항: Celery 사용 시)

### 설치 및 실행

#### 1️⃣ 저장소 클론
```bash
git clone [repository-url]
cd final-pjt
```

#### 2️⃣ 백엔드 설정

**Windows:**
```bash
cd backend

# 가상환경 생성 및 활성화
python -m venv venv
venv\Scripts\activate

# 패키지 설치
pip install -r requirements.txt

# 환경변수 설정
copy .env.example .env
# .env 파일을 열어 필요한 값 입력

# 마이그레이션 실행
python manage.py migrate

# (권장) 모든 데이터 한 번에 로드
python manage.py load_all_data --clear

# 또는 개별 로드
python manage.py loaddata fixtures/accounts.json
python manage.py loaddata fixtures/policies.json
python manage.py loaddata fixtures/community.json

# 서버 실행
python manage.py runserver
```

**Mac/Linux:**
```bash
cd backend

# 가상환경 생성 및 활성화
python3 -m venv venv
source venv/bin/activate

# 패키지 설치
pip install -r requirements.txt

# 환경변수 설정
cp .env.example .env

# 마이그레이션 실행
python manage.py migrate

# (권장) 모든 데이터 한 번에 로드
python manage.py load_all_data --clear

# 서버 실행
python manage.py runserver
```

→ Backend URL: `http://127.0.0.1:8000/`

#### 3️⃣ 프론트엔드 설정 (새 터미널)

```bash
cd frontend

# 패키지 설치
npm install

# 개발 서버 실행
npm run dev
```

→ Frontend URL: `http://localhost:5173/`

---

## 📚 API 문서

자세한 API 명세는 [API 명세.md](docs/API%20명세.md)를 참조하세요.

### 주요 엔드포인트

| 카테고리 | 엔드포인트 | 설명 |
|---------|----------|------|
| **Auth** | `POST /api/accounts/signup/` | 회원가입 |
| | `POST /api/accounts/login/` | 로그인 |
| **Policy** | `GET /api/policies/` | 정책 목록 (필터링, 검색) |
| | `GET /api/policies/<id>/` | 정책 상세조회 |
| | `POST /api/policies/<id>/reviews/` | 정책 후기 작성 |
| **Job** | `GET /api/jobs/` | 채용공고 목록 |
| | `GET /api/jobs/<id>/` | 채용공고 상세조회 |
| **Community** | `GET /api/community/posts/` | 커뮤니티 게시글 목록 |
| | `POST /api/community/posts/` | 게시글 작성 |
| **Bookmark** | `POST /api/policies/<id>/bookmark/` | 정책 북마크 |
| | `POST /api/jobs/<id>/bookmark/` | 채용공고 북마크 |

---

## 🔑 주요 기능 설명

### 1. 사용자 온보딩
- 기본정보 입력 (생년, 지역, 학력)
- 취약계층 자격 분류 선택 (NEET, 장애인, 저소득층, 어르신, 경력단절)
- 관심분야 설정
- 경험치 및 망치 레벨 시스템 자동 적용

### 2. 맞춤형 정책 추천 (하이브리드 시스템)
- **규칙 기반 필터링**: 사용자 프로필(지역, 학력, 연령, 취약계층) 자동 매칭
- **AI 기반 추천**: 사용자 활동 패턴 및 유사 사용자 분석
- 인기도, 최신순, 마감임박순 정렬 옵션
- 상세 정책 정보, 지원 자격, 필요 서류 한눈에 확인
- 정책 후기 및 좋아요 기능

### 3. 채용공고 연계 (3가지 카테고리)
- **전체 채용공고**: 모든 채용 정보 통합 제공
- **장애인 채용공고**: 장애인고용공단 API 연동 (api_source: pwd)
- **어르신 채용공고**: 노인인력개발원 API 연동 (api_source: silver)
- 외부 API 데이터 자동 수집 (Celery 스케줄링)
- 지역, 고용형태, 키워드 필터링
- 북마크 기능으로 관심 공고 저장

### 4. 커뮤니티 (4가지 카테고리)
- 💡 **팁(tip)**: 취업 노하우 및 준비 팁 공유
- ❓ **질문(question)**: 궁금한 점 질문하고 답변받기
- 🎉 **성공후기(success)**: 취업 성공 사례 및 경험 공유
- 💬 **잡담(review)**: 일상 이야기, 응원 메시지
- 댓글 기능을 통한 상호작용 및 커뮤니티 활성화
- 게시글 작성 시 경험치 획득

---

## 📊 데이터베이스 구조

![ERD](img/ERD.png)

주요 모델:

- **User**: 사용자 정보 및 취약계층 분류
- **Policy**: 정부 지원 정책 정보
- **PolicyReview**: 정책에 대한 사용자 후기
- **Job**: 채용공고
- **JobBookmark**: 채용공고 북마크
- **Post**: 커뮤니티 게시글
- **Comment**: 게시글 댓글
- **ReviewLike**: 정책 후기 좋아요

자세한 ERD는 [ERD 구조.md](docs/ERD%20구조.md)를 참조하세요.

---

## 🌿 브랜치 전략

```
develop (메인 개발 브랜치)
├── feature/auth         (인증 관련)
├── feature/policy       (정책 관련)
├── feature/job          (채용공고 관련)
├── feature/community    (커뮤니티)
└── feature/ui           (UI/UX 개선)
```

- `master`: 프로덕션 릴리즈
- `develop`: 통합 개발 브랜치
- `feature/*`: 기능 개발 브랜치

---

## 🔧 주요 설정 파일

### Backend
- `backend/config/settings.py`: Django 설정
- `backend/config/celery.py`: Celery 설정
- `backend/.env.example`: 환경변수 템플릿

### Frontend
- `frontend/vite.config.js`: Vite 빌드 설정
- `frontend/src/router/index.js`: 라우팅 설정
- `frontend/src/stores/`: Pinia 스토어

---

## 📝 추가 문서

### 기술 문서
- [API 명세](docs/API%20명세.md) - REST API 상세 문서
- [ERD 구조](docs/ERD%20구조.md) - 데이터베이스 스키마
- [라우팅 설계](docs/라우팅%20설계.js) - 프론트엔드 라우팅 구조
- [Celery 설정 가이드](backend/CELERY_SETUP.md) - 비동기 작업 설정
- [데이터 로딩 가이드](backend/DATA_LOADING_GUIDE.md) - 초기 데이터 로딩


---

## 🎯 코드 품질

### 리팩토링 및 최적화
- **프론트엔드**: 모든 console.log 문 제거 (프로덕션 환경 최적화)
- **백엔드**:
  - Import 구문 파일 상단으로 정리 (PEP 8 준수)
  - 상수 분리 (`accounts/constants.py`, `policies/constants.py`)
  - 명확한 예외 처리 개선
- **데이터 완성도**: 모든 커뮤니티 카테고리 더미 데이터 완비

### 코드 컨벤션
- Python: PEP 8 스타일 가이드 준수
- JavaScript: ESLint 규칙 적용
- Vue: Composition API 일관성 유지
- 명명 규칙: 명확하고 의미 있는 변수/함수명 사용

---

## 🐛 문제 해결

### 포트 충돌
```bash
# 다른 포트에서 실행
python manage.py runserver 8001
npm run dev -- --port 5174
```

### 마이그레이션 에러
```bash
# 마이그레이션 초기화 (개발용)
python manage.py migrate --fake-initial
```

### Celery 연결 실패
```bash
# Redis 실행 확인 (필요 시)
redis-cli ping
# -> PONG 출력되어야 함
```

---

## 💭 프로젝트 회고

### 👨‍💻 기남 (백엔드 & AI)

**가장 도전적이었던 부분**
```
외부 API 3개를 연동하면서 데이터 수집의 어려움을 경험했다.
특히 온통청년 API의 1,600개 정책 데이터를 로딩할 때 타임아웃 문제가 발생했고,
페이지네이션과 bulk_create를 활용한 배치 처리로 해결했다.

장애인고용공단, 노인인력개발원 API를 연동하여
다양한 채용공고 데이터를 통합하는 시스템을 구축했다.
```

**AI 추천 시스템 구현**
```
AI 추천 시스템 구현은 특히 도전적이었다.
처음엔 모든 정책을 GPT에 전달했다가 비용 문제에 직면했고,
규칙 기반 필터링으로 후보를 20개로 줄인 뒤 AI로 분석하는
하이브리드 방식으로 전환해 API 호출 비용을 98% 감소시켰다.

Fallback 전략을 구현해 AI 실패 시에도
규칙 기반 추천으로 자동 전환되도록 하여 안정성을 확보했다.
```

**성능 최적화 경험**
```
N+1 쿼리 문제를 해결하면서 Django ORM의 깊이를 이해했다.
select_related와 prefetch_related를 적절히 활용해
정책 상세 조회 시 쿼리 수를 15개에서 3개로 줄였고,
annotate와 Count를 사용해 좋아요 개수를 효율적으로 계산했다.

이 과정에서 데이터베이스 설계와 쿼리 최적화의 중요성을 실감했다.
```

**배운 점**
```
✅ 외부 API 연동 시 에러 핸들링과 재시도 로직의 중요성
✅ 비용을 고려한 AI 서비스 설계 필요성
✅ 쿼리 최적화가 사용자 경험에 미치는 영향
✅ 테스트 주도 개발(TDD)의 필요성 (아쉬운 점)
```

---

### 👩‍💻 서진 (풀스택 개발 & UI/UX)

**Celery 비동기 작업 시스템 구축**
```
백엔드에서 Celery와 Redis를 활용한 비동기 작업 시스템을 구축했다.
장애인고용공단, 노인인력개발원 채용공고를 매일 새벽 자동으로 수집하는
스케줄러를 설정하면서 비동기 처리의 중요성을 배웠다.

Beat 스케줄러로 주기적인 작업을 관리하고,
중복 제거 로직을 구현해 데이터 품질을 유지했다.
확장 가능한 아키텍처 설계의 중요성을 실감했다.
```

**카툰 스타일 UI 구현**
```
처음엔 Vue 3 Composition API가 낯설었지만,
재사용 가능한 컴포넌트를 만들면서 Vue의 강력함을 느꼈다.

특히 카툰 스타일 UI를 구현하면서 디자인의 중요성을 배웠다.
압정으로 꽂힌 메모지 디자인, 부드러운 색감, 호버 효과 등
작은 디테일이 사용자에게 '따뜻함'을 전달한다는 걸 깨달았다.
기술만큼 감성적인 요소도 중요하다는 교훈을 얻었다.
```

**상태 관리와 사용자 경험**
```
정책 목록 → 상세 페이지 → 뒤로가기 시
필터 상태가 초기화되는 문제를 해결하는 과정이 인상 깊었다.

Pinia Store에 필터 상태와 스크롤 위치를 저장하고,
URL 쿼리 파라미터로 상태를 관리하는 방식을 구현했다.
작은 개선이지만 사용자 경험에 큰 차이를 만든다는 것을 배웠다.
```

**반응형 디자인과 접근성**
```
모바일, 태블릿, 데스크톱 모두에서 자연스러운 UI를 만들기 위해
Bootstrap의 그리드 시스템과 미디어 쿼리를 적극 활용했다.

특히 드롭다운 네비게이션 구조를 개편하면서
사용자가 정보를 찾기 쉽게 만드는 것이 얼마나 중요한지 알았다.
햄버거 메뉴 자동 닫힘 기능 같은 작은 UX 개선이
전체적인 완성도를 높인다는 것도 배웠다.
```

**배운 점**
```
✅ Celery를 활용한 비동기 작업 처리와 스케줄링
✅ Composition API의 재사용성과 유지보수성
✅ 디자인 감성이 사용자 경험에 미치는 영향
✅ 상태 관리의 중요성 (Pinia Store 활용)
✅ 사용자 중심 사고의 필요성
```

---

### 🤝 팀 회고

**잘한 점**
- ✅ **명확한 타겟 설정**: 취약계층에 특화된 서비스로 차별화
- ✅ **실질적인 기능 구현**: AI 추천, 외부 API 연동, 비동기 작업 등
- ✅ **사용자 경험 최우선**: 카툰 스타일 UI, 필터 상태 유지 등
- ✅ **역할 분담 명확**: 백엔드/프론트엔드 각자의 영역에서 전문성 발휘
- ✅ **원활한 소통**: Git 브랜치 전략, 정기적인 코드 리뷰

**아쉬운 점**
- ⚠️ **초기 기획 단계 부족**: 일부 기능은 개발 중 추가되어 일정 지연
- ⚠️ **테스트 코드 부족**: 단위 테스트, 통합 테스트 미흡
- ⚠️ **성능 최적화 여지**: 이미지 레이지 로딩, 캐싱 등 추가 개선 필요
- ⚠️ **모바일 최적화**: 터치 인터랙션, 세로 화면 최적화 보완 필요

**배운 점**
- 💡 **기획 의도가 명확하면 개발도 명확하다**: "벽을 부수자"는 컨셉이 모든 기능의 기준점
- 💡 **사용자 관점에서 생각하는 습관**: 기술보다 사용자 경험이 우선
- 💡 **협업 도구의 중요성**: Git, 문서화, API 명세의 가치
- 💡 **문제 해결 능력 향상**: 타임아웃, CORS, 상태 관리 등 다양한 문제 극복
- 💡 **비용을 고려한 설계**: AI API 비용 최적화 경험

**향후 개선 계획**
```
단기 (1개월)
📌 성능 최적화 (이미지 레이지 로딩, DB 인덱스)
📌 모바일 UX 개선 (터치 최적화, 반응형 보완)
📌 알림 기능 (새 정책, 댓글 알림)

중기 (3개월)
📌 기업 회원 시스템 (직접 채용공고 등록)
📌 AI 챗봇 (정책 추천, 서류 작성 도우미)

장기 (6개월+)
📌 정부/지자체 파트너십
📌 iOS/Android 네이티브 앱 출시
📌 전국 확대 및 오프라인 연계
```

---

## 📄 라이선스

이 프로젝트는 SSAFY 프로젝트입니다.

