from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator



# Create your models here.
class User(AbstractUser):
    """
    커스텀 사용자 모델
    - AbstractUser를 확장하여 취약계층 분류, 게이미피케이션 요소 추가
    """

    # 학력 선택지
    EDUCATION_CHOICES = [
        ('none', '무학'),
        ('high', '고졸'),
        ('college', '전문대졸'),
        ('university', '대졸 이상'),
    ]

    # 개인정보
    birth_year = models.IntegerField(
        verbose_name='출생년도',
        validators=[
            MinValueValidator(1900),
            MaxValueValidator(2100)
        ],
        help_text='만 나이 계산에 사용',
        default=2000,
        blank=True
    )
    
    region = models.CharField(
        max_length=50,
        verbose_name='거주지역',
        help_text='예: 서울, 경기, 부산 등',
        default='서울',
        blank=True        
    )
    
    education = models.CharField(
        max_length=20,
        choices=EDUCATION_CHOICES,
        verbose_name='학력',
        default='university',
        blank=True
    )
    
    # 취약계층 분류 (다중 선택 가능)
    is_neet = models.BooleanField(
        default=False,
        verbose_name='NEET 여부',
        help_text='니트족(Not in Education, Employment or Training)'
    )
    
    is_disabled = models.BooleanField(
        default=False,
        verbose_name='장애인 여부'
    )
    
    is_low_income = models.BooleanField(
        default=False,
        verbose_name='저소득층 여부'
    )
    
    is_career_break = models.BooleanField(
        default=False,
        verbose_name='경력단절 여부'
    )
    
    # 관심분야 (JSON 필드로 다중 관심사 저장)
    interests = models.JSONField(
        default=list,
        blank=True,
        verbose_name='관심분야',
        help_text='예: ["IT", "서비스", "제조"]'
    )

    # 자기소개 (AI 추천 정확도 향상)
    bio = models.TextField(
        max_length=500,
        blank=True,
        verbose_name='자기소개',
        help_text='당신의 상황, 관심사, 목표를 자유롭게 적어주세요. AI 추천에 활용됩니다.'
    )

    # 게이미피케이션 요소
    experience = models.IntegerField(
        default=0,
        verbose_name='경험치',
        help_text='활동 시 증가하는 포인트'
    )
    
    hammer_level = models.IntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        verbose_name='망치 레벨',
        help_text='경험치 누적으로 레벨업'
    )
    
    is_employed = models.BooleanField(
        default=False,
        verbose_name='취업 성공 여부',
        help_text='벽을 부순 상태'
    )

    # 온보딩
    onboarding_completed = models.BooleanField(
        default=False,
        verbose_name='온보딩 완료 여부',
        help_text='첫 방문 온보딩 완료 상태'
    )

    # 타임스탬프
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='가입일')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='수정일')
    
    class Meta:
        db_table = 'users'
        verbose_name = '사용자'
        verbose_name_plural = '사용자들'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.username} (Lv.{self.hammer_level})"
    
    def add_experience(self, amount):
        """
        경험치 추가 및 레벨업 처리
        """
        self.experience += amount
        
        # 레벨업 로직 (100 경험치마다 1레벨)
        new_level = min((self.experience // 100) + 1, 10)
        if new_level > self.hammer_level:
            self.hammer_level = new_level
        
        self.save()
        return self.hammer_level
    
    @property
    def age(self):
        """현재 만 나이 계산"""
        from datetime import datetime
        current_year = datetime.now().year
        return current_year - self.birth_year
    
    @property
    def target_tags(self):
        """취약계층 태그 리스트 반환"""
        tags = []
        if self.is_neet:
            tags.append('neet')
        if self.is_disabled:
            tags.append('disabled')
        if self.is_low_income:
            tags.append('low_income')
        if self.is_career_break:
            tags.append('career_break')
        return tags