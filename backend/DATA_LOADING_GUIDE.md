# 데이터 로딩 가이드

## 🚀 빠른 시작 (한번에 모든 데이터 로드)

```bash
# 모든 초기 데이터를 한번에 로드
python manage.py load_all_data

# API 로드 건너뛰기 (fixtures만)
python manage.py load_all_data --skip-api

# 정책 데이터 개수 제한
python manage.py load_all_data --policy-limit 100
```

이 커맨드는 다음을 순서대로 실행합니다:
1. Accounts fixtures 로드
2. Community fixtures 로드
3. 온통청년 API에서 정책 데이터 로드
4. 데이터베이스 통계 출력

---

## 📋 개별 데이터 로드 방법

### 1. Fixtures 로드

```bash
# 사용자 데이터
python manage.py loaddata accounts/fixtures/accounts.json

# 커뮤니티 데이터
python manage.py loaddata community/fixtures/community.json
```

### 2. 정책 데이터 로드 (온통청년 API)

```bash
# 기본 (최대 5000개)
python manage.py load_youth_policies

# 개수 제한
python manage.py load_youth_policies --limit 100
```

**주의:** 환경변수 `YOUTH_API_KEY`와 `VWORLD_API_KEY`가 설정되어 있어야 합니다.

---

## 🔄 자동화 (Celery)

Celery를 사용하여 정기적으로 정책 데이터를 자동 업데이트할 수 있습니다.

### Celery 실행

```bash
# 1. Redis 실행 (별도 터미널)
redis-server

# 2. Celery Worker 실행 (별도 터미널)
celery -A config worker -l info --pool=solo

# 3. Celery Beat 실행 (별도 터미널)
celery -A config beat -l info
```

### 수동 동기화 (API 요청)

관리자 권한으로 로그인 후:

```bash
POST /api/policies/sync/
```

또는 Django shell에서:

```python
from policies.services import sync_policies_from_api
stats = sync_policies_from_api()
print(stats)
```

---

## 🛠️ 개선된 주요 기능

### 1. 공통 유틸리티 모듈 (`policies/utils.py`)

중복 코드를 제거하고 다음 기능을 제공합니다:

- **RegionMapper**: VWORLD API로 법정동코드 → 지역명 매핑
- **parse_date**: 날짜 문자열 파싱
- **extract_age_range**: 나이 범위 추출
- **extract_target_tags**: 취약계층 태그 추출
- **parse_education**: 학력 파싱
- **parse_career**: 경력 파싱
- **parse_int**: 안전한 정수 변환

### 2. 향상된 자동화 로직 (`services.py`)

수동 로드 스크립트와 동일한 품질의 데이터 처리:

- ✅ VWORLD API 지역 매핑 통합
- ✅ 취약계층 태그 자동 추출
- ✅ 코드 중복 제거
- ✅ 에러 처리 개선

### 3. 통합 데이터 로드 커맨드 (`load_all_data`)

여러 커맨드를 실행하는 번거로움 제거:

- ✅ 한번의 명령으로 모든 데이터 로드
- ✅ 진행상황 시각적 표시
- ✅ 에러 발생 시에도 계속 진행
- ✅ 최종 통계 요약

---

## 🔑 필수 환경 변수

`.env` 파일에 다음 변수를 설정하세요:

```env
# Django 기본
SECRET_KEY=your-secret-key

# 온통청년 API
YOUTH_API_KEY=your-youth-api-key

# VWORLD 지역 매핑 API
VWORLD_API_KEY=your-vworld-api-key

# 잡아바 API (선택사항)
JOBABA_API_KEY=your-jobaba-api-key

# GMS AI API (AI 추천용)
GMS_API_KEY=your-gms-api-key
```

---

## 📊 데이터 구조

### 정책 데이터 필드

- **category**: 한글 카테고리 (대출, 보조금, 인턴, 중소기업 등)
- **region**: 법정동코드에서 매핑된 지역명 (서울특별시, 경기도 등)
- **target_tags**: 취약계층 태그 (neet, low_income, disabled, career_break)
- **age_min/max**: 나이 제한
- **application_start/end**: 신청 기간

### 카테고리 목록

온통청년 API에서 자동으로 가져오는 실제 카테고리:

- 인턴, 중소기업, 벤처
- 교육지원, 장기미취업청년, 청년가장
- 대출, 보조금, 바우처
- 맞춤형상담서비스, 해외진출
- 공공임대주택, 신용회복, 육아, 출산, 주거지원, 금리혜택

---

## 🐛 트러블슈팅

### API 키 오류

```
CommandError: 환경변수 YOUTH_API_KEY가 설정되지 않았습니다.
```

**해결:** `.env` 파일에 API 키 추가

### 지역 매핑 실패

```
⚠️ VWORLD_API_KEY가 설정되지 않았습니다.
```

**해결:** VWORLD API 키 설정 (없으면 운영기관명을 지역으로 사용)

### Redis 연결 오류 (Celery)

```
Error: redis.exceptions.ConnectionError
```

**해결:** Redis 서버 실행 확인

### Migration 오류

```
django.db.utils.OperationalError: no such table
```

**해결:**
```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 📝 사용 예시

### 개발 환경 초기 설정

```bash
# 1. 마이그레이션
python manage.py migrate

# 2. 모든 데이터 로드 (100개만)
python manage.py load_all_data --policy-limit 100

# 3. 슈퍼유저 생성
python manage.py createsuperuser

# 4. 서버 실행
python manage.py runserver
```

### 운영 환경 데이터 업데이트

```bash
# Celery로 자동화 (권장)
celery -A config worker -l info --pool=solo
celery -A config beat -l info

# 또는 수동 업데이트
python manage.py load_youth_policies --limit 5000
```

---

## 🔗 관련 파일

- `policies/utils.py`: 공통 유틸리티 함수
- `policies/services.py`: API 연동 서비스 (자동화용)
- `policies/management/commands/load_youth_policies.py`: 수동 로드 커맨드
- `policies/management/commands/load_all_data.py`: 통합 로드 커맨드
- `policies/tasks.py`: Celery 자동화 태스크
