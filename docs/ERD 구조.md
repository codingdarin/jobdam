# JobDam 최종 ERD

## 1. User (사용자)

```python
User (AbstractUser 확장)
# 기본 (Django 제공)
- id (PK)
- username (CharField, unique=True)
- email (EmailField)
- password (hashed)

# 개인정보
- birth_year (IntegerField)
- region (CharField, max=50)
  # 서울특별시, 경기도, 부산광역시 등
- education (CharField, choices, max=20)
  # none/high/college/university

# 취약계층 분류
- is_neet (BooleanField, default=False)
- is_disabled (BooleanField, default=False)
- is_low_income (BooleanField, default=False)
- is_career_break (BooleanField, default=False)

# 관심분야
- interests (JSONField, default=list)
  # ["IT", "서비스", "제조"] 등

# 자기소개
- bio (TextField, max=500, blank=True)
  # AI 추천 정확도 향상용

# 게이미피케이션
- experience (IntegerField, default=0)
- hammer_level (IntegerField, default=1)
- is_employed (BooleanField, default=False)

# 온보딩
- onboarding_completed (BooleanField, default=False)

# 메타
- created_at (DateTimeField, auto_now_add=True)
- updated_at (DateTimeField, auto_now=True)

# Property
@property
def age(self):  # 현재 나이 계산
@property
def target_tags(self):  # ['neet', 'low_income'] 등

# Method
def add_experience(points):  # 경험치 추가 및 레벨업
```

---

## 2. Policy (정책/채용)

```python
Policy
# 기본 정보
- id (PK)
- title (CharField, max=200)
- content (TextField)
- organization (CharField, max=100)
- policy_type (CharField, choices=['policy', 'job'], max=20)
- category (CharField, choices, max=50, null=True, blank=True)
  # 대출/보조금/바우처/금리혜택/교육지원/맞춤형상담서비스/인턴/벤처/
  # 중소기업/청년가장/장기미취업청년/공공임대주택/신용회복/육아/출산/
  # 해외진출/주거지원 (온통청년 API plcyKywdNm 실제 값)

# 조건
- region (CharField, max=500)  # ⚡ 변경: 여러 지역 콤마로 구분
  # "서울특별시,경기도,인천광역시"
- age_min (IntegerField, null=True, blank=True)
- age_max (IntegerField, null=True, blank=True)
- education (CharField, choices, max=20, null=True, blank=True)
  # none/high/college/university
- career (CharField, choices, max=20, null=True, blank=True)
  # none/new/experienced
- salary (CharField, max=100, null=True, blank=True)

# 상세 정보
- support_detail (TextField, null=True, blank=True)
- recruitment_count (IntegerField, null=True, blank=True)

# 기간
- application_start (DateField, null=True, blank=True)
- application_end (DateField, null=True, blank=True)

# 추가
- target_tags (CharField, max=200, blank=True)
  # "neet,disabled,low_income,career_break"
- source_url (URLField, max=500)
- api_source (CharField, choices, max=20, default='manual')
  # youthcenter/gyeonggi/manual
- external_id (CharField, max=100, null=True, blank=True)
- view_count (IntegerField, default=0)

# 메타
- created_at (DateTimeField, auto_now_add=True)
- updated_at (DateTimeField, auto_now=True)

# Property
@property
def is_deadline_passed(self):  # 마감일 지났는지
@property
def status(self):  # upcoming/ongoing/closed
@property
def days_remaining(self):  # 남은 일수

# Method
def increment_view_count(self):  # 조회수 증가

# Indexes
class Meta:
    indexes = [
        ('policy_type', 'category'),
        ('region',),
        ('application_end',),
        ('-created_at',),
    ]
```

---

## 3. Review (후기)

```python
Review
- id (PK)
- policy (FK → Policy, on_delete=CASCADE, related_name='reviews')
- user (FK → User, on_delete=CASCADE, related_name='reviews')
- rating (IntegerField, validators=[1-5])
- content (TextField)
- created_at (DateTimeField, auto_now_add=True)
- updated_at (DateTimeField, auto_now=True)

# ⚡ 중복 방지: 한 사용자는 한 정책에 하나의 후기만 작성 가능
class Meta:
    unique_together = [['user', 'policy']]
    ordering = ['-created_at']

# Method
def create(self, validated_data):
    review = super().create(validated_data)
    review.user.add_experience(10)  # 후기 작성 시 경험치 지급
    return review
```

---

## 4. Bookmark (북마크)

```python
Bookmark
- id (PK)
- user (FK → User, on_delete=CASCADE, related_name='bookmarks')
- policy (FK → Policy, on_delete=CASCADE, related_name='bookmarks')
- created_at (DateTimeField, auto_now_add=True)

# Unique Together: 중복 북마크 방지
class Meta:
    unique_together = [['user', 'policy']]
    ordering = ['-created_at']

# Method
def create(self, validated_data):
    bookmark = super().create(validated_data)
    bookmark.user.add_experience(2)  # 북마크 추가 시 경험치 지급
    return bookmark
```

---

## 5. Post (커뮤니티 게시글)

```python
Post
- id (PK)
- user (FK → User, on_delete=CASCADE, related_name='posts')
- title (CharField, max=200)
- content (TextField)
- category (CharField, choices, max=20)
  # info(팁)/question(질문)/success(성공후기)/review(잡담)
- image (ImageField, upload_to='posts/', null=True, blank=True)
- view_count (IntegerField, default=0)  # ⚡ 추가됨
- created_at (DateTimeField, auto_now_add=True)
- updated_at (DateTimeField, auto_now=True)

# Method
def increment_view_count(self):  # 조회수 증가

# Note
- comment_count는 annotate로 동적 계산 (정렬 및 성능 최적화)

# Indexes
class Meta:
    indexes = [
        ('category',),
        ('-created_at',),
    ]
    ordering = ['-created_at']
```

---

## 6. Comment (댓글)

```python
Comment
- id (PK)
- post (FK → Post, on_delete=CASCADE, related_name='comments')
- user (FK → User, on_delete=CASCADE, related_name='comments')
- content (TextField)
- created_at (DateTimeField, auto_now_add=True)
- updated_at (DateTimeField, auto_now=True)

class Meta:
    ordering = ['created_at']  # 댓글은 오래된 순 정렬
```

---

## 7. ReviewLike (후기 좋아요)

```python
ReviewLike
- id (PK)
- user (FK → User, on_delete=CASCADE, related_name='review_likes')
- review (FK → Review, on_delete=CASCADE, related_name='likes')
- created_at (DateTimeField, auto_now_add=True)

# Unique Together: 중복 좋아요 방지
class Meta:
    unique_together = [['user', 'review']]
    ordering = ['-created_at']
```

---

## 8. JobSupportCenter (취업지원기관)

```python
JobSupportCenter
# 기본 정보
- id (PK)
- name (CharField, max=200)
- address (CharField, max=300)

# 좌표
- latitude (DecimalField, max_digits=10, decimal_places=7)
- longitude (DecimalField, max_digits=10, decimal_places=7)

# 추가 정보
- phone (CharField, max=20, blank=True)
- description (TextField, blank=True)

# 외부 API 정보
- external_id (CharField, max=100, blank=True, unique=True)
  # 경기데이터드림 API의 원본 ID

# 메타
- created_at (DateTimeField, auto_now_add=True)
- updated_at (DateTimeField, auto_now=True)

# Indexes
class Meta:
    indexes = [
        ('latitude', 'longitude'),
        ('name',),
    ]
    ordering = ['name']
```

---

## 9. Job (채용공고)

```python
Job
# 기본 정보
- id (PK)
- company_name (CharField, max=200)
- job_title (CharField, max=300)

# 근무 조건
- employment_type (CharField, max=50)  # 상용직, 계약직 등
- entry_type (CharField, max=50, default='무관')  # 신입/경력

# 자격 요건
- required_career (CharField, max=100, default='무관')
- required_education (CharField, max=100, default='무관')

# 급여
- salary (CharField, max=100)
- salary_type (CharField, max=20)  # 월급, 시급

# 연락처 및 위치
- contact (CharField, max=50)
- address (TextField)

# 채용 기간
- recruitment_period (CharField, max=100)

# 등록 정보
- registration_agency (CharField, max=200)
- posted_date (DateField)
- registered_date (DateField)

# 조회수
- view_count (IntegerField, default=0)

# 외부 API 정보
- external_id (CharField, max=100, blank=True, unique=True)
- api_source (CharField, max=20, default='pwd')
  # pwd: 장애인고용공단, silver: 노인인력개발원

# 메타
- created_at (DateTimeField, auto_now_add=True)
- updated_at (DateTimeField, auto_now=True)

# Method
def increment_view_count(self):  # 조회수 증가

# Indexes
class Meta:
    indexes = [
        ('-posted_date',),
        ('employment_type',),
        ('company_name',),
    ]
    ordering = ['-posted_date', '-created_at']
```

---

## 10. JobBookmark (채용공고 북마크)

```python
JobBookmark
- id (PK)
- user (FK → User, on_delete=CASCADE, related_name='job_bookmarks')
- job (FK → Job, on_delete=CASCADE, related_name='bookmarks')
- created_at (DateTimeField, auto_now_add=True)

# Unique Together: 중복 북마크 방지
class Meta:
    unique_together = [['user', 'job']]
    ordering = ['-created_at']
```

---

## 관계도

```
User 1:N Review        (사용자 → 후기)
User 1:N Bookmark      (사용자 → 정책 북마크)
User 1:N JobBookmark   (사용자 → 채용공고 북마크)
User 1:N Post          (사용자 → 게시글)
User 1:N Comment       (사용자 → 댓글)
User 1:N ReviewLike    (사용자 → 후기 좋아요)

Policy 1:N Review      (정책 → 후기)
Policy 1:N Bookmark    (정책 → 북마크)

Job 1:N JobBookmark    (채용공고 → 북마크)

Post 1:N Comment       (게시글 → 댓글)

Review 1:N ReviewLike  (후기 → 좋아요)
```

---

## Unique Constraints

### Review
- `(user, policy)`: 한 사용자는 한 정책에 하나의 후기만 작성 가능

### Bookmark
- `(user, policy)`: 한 사용자는 한 정책을 한 번만 북마크 가능

### JobBookmark
- `(user, job)`: 한 사용자는 한 채용공고를 한 번만 북마크 가능

### ReviewLike
- `(user, review)`: 한 사용자는 한 후기에 한 번만 좋아요 가능

---

## Indexes (성능 최적화)

### Policy
- `(policy_type, category)`: 정책 타입 + 카테고리 조합 조회
- `(region,)`: 지역별 검색
- `(application_end,)`: 마감일 정렬
- `(-created_at,)`: 최신순 정렬

### Post
- `(category,)`: 카테고리별 검색
- `(-created_at,)`: 최신순 정렬

---

## 주요 비즈니스 로직

### 경험치 시스템
- **후기 작성**: +10 경험치
- **게시글 작성**: +5 경험치
- **댓글 작성**: +3 경험치
- **북마크 추가**: +2 경험치
- **취업 성공**: +100 경험치

### 레벨 시스템 (망치 레벨)
- **Lv 1**: 0-99 경험치 (🔨 나무망치)
- **Lv 2**: 100-299 경험치 (🔨 돌망치)
- **Lv 3**: 300-599 경험치 (🔨 철망치)
- **Lv 4**: 600-999 경험치 (🔨 금망치)
- **Lv 5**: 1000+ 경험치 (🔨 다이아망치)

---

## 최신 변경사항

### 2025-12-26 (v1.5)
- ✅ **Job**: 채용공고 모델 추가 (장애인고용공단, 노인인력개발원 API 연동)
- ✅ **JobBookmark**: 채용공고 북마크 모델 추가
- ✅ **User.bio**: 자기소개 필드 추가 (AI 추천 정확도 향상)
- ✅ **Post.category**: 'review'(잡담) 카테고리 추가

### 2025-12-24 (v1.4)
- ✅ **ReviewLike**: 후기 '도움이 돼요' 기능 추가 (M2M 관계)
- ✅ **쿼리 최적화**: select_related, prefetch_related, annotate + Count 적용

### 2025-12-24 (v1.3)
- ✅ **User**: onboarding_completed 필드 추가 (온보딩 시스템)
- ✅ **Policy.category**: 실제 온통청년 API 카테고리로 변경 (대출/보조금/바우처 등)
- ✅ **JobSupportCenter**: 취업지원기관 모델 추가 (경기데이터드림 API 연동)

### 2025-12-23 (v1.2)
- ✅ **Policy.region**: max_length=50 → 500 (여러 지역 저장 가능)
- ✅ **Review**: unique_together 추가 (중복 후기 방지)
- ✅ **Post**: view_count 필드 추가
- ✅ **Post**: comment_count property 추가

### 2025-12-10 (v1.1)
- ✅ 초기 DB 설계 완료
- ✅ 게이미피케이션 시스템 추가
- ✅ 북마크 기능 추가
