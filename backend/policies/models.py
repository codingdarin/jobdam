from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import datetime, date

# Create your models here.

class Policy(models.Model):
    """
    정책 및 채용 정보 통합 모델
    """
    
    # 정책 타입
    POLICY_TYPE_CHOICES = [
        ('policy', '청년정책'),
        ('job', '채용공고'),
    ]
    
    # 카테고리 (온통청년 API plcyKywdNm 실제 값)
    # 일자리 분야에서 주로 나오는 카테고리들
    CATEGORY_CHOICES = [
        ('대출', '대출'),
        ('보조금', '보조금'),
        ('바우처', '바우처'),
        ('금리혜택', '금리혜택'),
        ('교육지원', '교육지원'),
        ('맞춤형상담서비스', '맞춤형상담서비스'),
        ('인턴', '인턴'),
        ('벤처', '벤처'),
        ('중소기업', '중소기업'),
        ('청년가장', '청년가장'),
        ('장기미취업청년', '장기미취업청년'),
        ('공공임대주택', '공공임대주택'),
        ('신용회복', '신용회복'),
        ('육아', '육아'),
        ('출산', '출산'),
        ('해외진출', '해외진출'),
        ('주거지원', '주거지원'),
    ]
    
    # 학력
    EDUCATION_CHOICES = [
        ('none', '학력무관'),
        ('high', '고졸'),
        ('college', '전문대졸'),
        ('university', '대졸'),
    ]
    
    # 경력
    CAREER_CHOICES = [
        ('none', '경력무관'),
        ('new', '신입'),
        ('experienced', '경력'),
    ]
    
    # API 소스
    API_SOURCE_CHOICES = [
        ('youthcenter', '온통청년'),
        ('gyeonggi', '잡아바'),
        ('manual', '수동입력'),
    ]
    
    # 기본 정보
    title = models.CharField(max_length=200, verbose_name='제목')
    content = models.TextField(verbose_name='내용')
    organization = models.CharField(max_length=100, verbose_name='운영기관')
    
    policy_type = models.CharField(
        max_length=20,
        choices=POLICY_TYPE_CHOICES,
        verbose_name='정책 타입'
    )
    
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        blank=True,
        null=True,
        verbose_name='카테고리'
    )
    
    # 조건
    region = models.CharField(max_length=500, verbose_name='지역', help_text='콤마로 구분된 지역명 (예: 서울특별시,경기도,인천광역시)')
    
    age_min = models.IntegerField(
        null=True, 
        blank=True,
        verbose_name='최소 나이'
    )
    
    age_max = models.IntegerField(
        null=True, 
        blank=True,
        verbose_name='최대 나이'
    )
    
    education = models.CharField(
        max_length=20,
        choices=EDUCATION_CHOICES,
        null=True,
        blank=True,
        verbose_name='학력조건'
    )
    
    career = models.CharField(
        max_length=20,
        choices=CAREER_CHOICES,
        null=True,
        blank=True,
        verbose_name='경력조건'
    )
    
    salary = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        verbose_name='급여정보'
    )
    
    # 상세 정보
    support_detail = models.TextField(
        null=True,
        blank=True,
        verbose_name='지원내용'
    )
    
    recruitment_count = models.IntegerField(
        null=True,
        blank=True,
        verbose_name='모집인원'
    )
    
    # 기간
    application_start = models.DateField(
        null=True,
        blank=True,
        verbose_name='신청시작일'
    )
    
    application_end = models.DateField(
        null=True,
        blank=True,
        verbose_name='신청마감일'
    )
    
    # 추가 정보
    target_tags = models.CharField(
        max_length=200,
        blank=True,
        verbose_name='대상태그',
        help_text='쉼표로 구분: neet,disabled,low_income,career_break'
    )
    
    source_url = models.URLField(
        max_length=500,
        verbose_name='출처 URL'
    )
    
    api_source = models.CharField(
        max_length=20,
        choices=API_SOURCE_CHOICES,
        default='manual',
        verbose_name='API 소스'
    )
    
    external_id = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        verbose_name='외부 ID',
        help_text='API에서 가져온 경우 원본 ID'
    )
    
    view_count = models.IntegerField(
        default=0,
        verbose_name='조회수'
    )
    
    # 타임스탬프
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='생성일')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일')
    
    class Meta:
        db_table = 'policies'
        verbose_name = '정책/채용'
        verbose_name_plural = '정책/채용 목록'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['policy_type', 'category']),
            models.Index(fields=['region']),
            models.Index(fields=['application_end']),
            models.Index(fields=['-created_at']),
        ]
    
    def __str__(self):
        return f"[{self.get_policy_type_display()}] {self.title}"
    
    @property
    def is_deadline_passed(self):
        """마감일이 지났는지 확인"""
        if not self.application_end:
            return False
        return date.today() > self.application_end
    
    @property
    def status(self):
        """정책 상태 반환"""
        if not self.application_end:
            return 'ongoing'
        
        today = date.today()
        
        if self.application_start and today < self.application_start:
            return 'upcoming'
        elif today > self.application_end:
            return 'closed'
        else:
            return 'ongoing'
    
    @property
    def days_remaining(self):
        """남은 일수 계산"""
        if not self.application_end:
            return None
        
        delta = self.application_end - date.today()
        return max(delta.days, 0)
    
    def increment_view_count(self):
        """조회수 증가"""
        self.view_count += 1
        self.save(update_fields=['view_count'])


class Review(models.Model):
    """
    정책/채용 후기
    """
    policy = models.ForeignKey(
        Policy,
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name='정책'
    )
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name='작성자'
    )
    
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        verbose_name='평점'
    )
    
    content = models.TextField(verbose_name='내용')
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='작성일')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일')
    
    class Meta:
        db_table = 'reviews'
        verbose_name = '후기'
        verbose_name_plural = '후기 목록'
        ordering = ['-created_at']
        # 한 사용자는 하나의 정책에 하나의 후기만 작성 가능
        unique_together = [['user', 'policy']]
    
    def __str__(self):
        return f"{self.user.username}의 {self.policy.title} 후기"


class Bookmark(models.Model):
    """
    북마크
    """
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bookmarks',
        verbose_name='사용자'
    )

    policy = models.ForeignKey(
        Policy,
        on_delete=models.CASCADE,
        related_name='bookmarks',
        verbose_name='정책'
    )

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='북마크일')

    class Meta:
        db_table = 'bookmarks'
        verbose_name = '북마크'
        verbose_name_plural = '북마크 목록'
        ordering = ['-created_at']
        unique_together = [['user', 'policy']]

    def __str__(self):
        return f"{self.user.username} - {self.policy.title}"


class ReviewLike(models.Model):
    """
    후기 도움이 돼요
    """
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='review_likes',
        verbose_name='사용자'
    )

    review = models.ForeignKey(
        Review,
        on_delete=models.CASCADE,
        related_name='likes',
        verbose_name='후기'
    )

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='좋아요일')

    class Meta:
        db_table = 'review_likes'
        verbose_name = '후기 좋아요'
        verbose_name_plural = '후기 좋아요 목록'
        ordering = ['-created_at']
        unique_together = [['user', 'review']]

    def __str__(self):
        return f"{self.user.username} - {self.review.id}"


class JobSupportCenter(models.Model):
    """
    취업지원기관
    """
    name = models.CharField(max_length=200, verbose_name='기관명')
    address = models.CharField(max_length=300, verbose_name='주소')

    # 좌표
    latitude = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        verbose_name='위도'
    )
    longitude = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        verbose_name='경도'
    )

    # 추가 정보
    phone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name='전화번호'
    )
    description = models.TextField(
        blank=True,
        verbose_name='설명'
    )

    # 외부 API 정보
    external_id = models.CharField(
        max_length=100,
        blank=True,
        unique=True,
        verbose_name='외부 ID',
        help_text='경기데이터드림 API의 원본 ID'
    )

    # 타임스탬프
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='생성일')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일')

    class Meta:
        db_table = 'job_support_centers'
        verbose_name = '취업지원기관'
        verbose_name_plural = '취업지원기관 목록'
        ordering = ['name']
        indexes = [
            models.Index(fields=['latitude', 'longitude']),
            models.Index(fields=['name']),
        ]

    def __str__(self):
        return self.name


class Job(models.Model):
    """
    장애인 채용공고
    """
    # 기본 정보
    company_name = models.CharField(max_length=200, verbose_name='업체명')
    job_title = models.CharField(max_length=300, verbose_name='직종명')

    # 근무 조건
    employment_type = models.CharField(max_length=50, verbose_name='고용형태')  # 상용직, 계약직 등
    entry_type = models.CharField(max_length=50, default='무관', verbose_name='신입/경력')

    # 자격 요건
    required_career = models.CharField(max_length=100, default='무관', verbose_name='경력요구')
    required_education = models.CharField(max_length=100, default='무관', verbose_name='학력요구')

    # 급여
    salary = models.CharField(max_length=100, verbose_name='급여')
    salary_type = models.CharField(max_length=20, verbose_name='급여형태')  # 월급, 시급

    # 연락처 및 위치
    contact = models.CharField(max_length=50, verbose_name='연락처')
    address = models.TextField(verbose_name='회사 주소')

    # 채용 기간
    recruitment_period = models.CharField(max_length=100, verbose_name='채용기간')

    # 등록 정보
    registration_agency = models.CharField(max_length=200, verbose_name='등록기관')
    posted_date = models.DateField(verbose_name='공고등록일')
    registered_date = models.DateField(verbose_name='등록일')

    # 조회수
    view_count = models.IntegerField(default=0, verbose_name='조회수')

    # 외부 API 정보
    external_id = models.CharField(
        max_length=100,
        blank=True,
        unique=True,
        verbose_name='외부 ID',
        help_text='외부 API의 원본 ID'
    )

    api_source = models.CharField(
        max_length=20,
        blank=True,
        default='pwd',
        verbose_name='API 출처',
        help_text='데이터 출처 (pwd: 장애인고용공단, silver: 노인인력개발원)'
    )

    # 타임스탬프
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='생성일')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일')

    class Meta:
        db_table = 'jobs'
        verbose_name = '채용공고'
        verbose_name_plural = '채용공고 목록'
        ordering = ['-posted_date', '-created_at']
        indexes = [
            models.Index(fields=['-posted_date']),
            models.Index(fields=['employment_type']),
            models.Index(fields=['company_name']),
        ]

    def __str__(self):
        return f"{self.company_name} - {self.job_title}"

    def increment_view_count(self):
        """조회수 증가"""
        self.view_count += 1
        self.save(update_fields=['view_count'])


class JobBookmark(models.Model):
    """
    채용공고 북마크
    """
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='job_bookmarks',
        verbose_name='사용자'
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name='bookmarks',
        verbose_name='채용공고'
    )

    created_at = models.DateTimeField(auto_now_add=True, verbose_name='북마크일')

    class Meta:
        db_table = 'job_bookmarks'
        verbose_name = '채용공고 북마크'
        verbose_name_plural = '채용공고 북마크 목록'
        ordering = ['-created_at']
        unique_together = [['user', 'job']]

    def __str__(self):
        return f"{self.user.username} - {self.job.job_title}"
