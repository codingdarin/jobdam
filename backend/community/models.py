from django.db import models
from django.conf import settings



# Create your models here.
class Post(models.Model):
    """
    커뮤니티 게시글
    """
    
    CATEGORY_CHOICES = [
        ('info', '팁'),
        ('question', '질문'),
        ('success', '성공후기'),
        ('review', '잡담'),
    ]
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='posts',
        verbose_name='작성자'
    )
    
    title = models.CharField(
        max_length=200,
        verbose_name='제목'
    )
    
    content = models.TextField(
        verbose_name='내용'
    )
    
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        verbose_name='카테고리'
    )
    
    image = models.ImageField(
        upload_to='posts/',
        null=True,
        blank=True,
        verbose_name='이미지'
    )
    
    view_count = models.IntegerField(
        default=0,
        verbose_name='조회수'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='작성일'
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='수정일'
    )
    
    class Meta:
        db_table = 'posts'
        verbose_name = '게시글'
        verbose_name_plural = '게시글 목록'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['category']),
            models.Index(fields=['-created_at']),
        ]
    
    def __str__(self):
        return f"[{self.get_category_display()}] {self.title}"
    
    def increment_view_count(self):
        """조회수 증가"""
        self.view_count += 1
        self.save(update_fields=['view_count'])


class Comment(models.Model):
    """
    게시글 댓글
    """
    
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name='게시글'
    )
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name='작성자'
    )
    
    content = models.TextField(
        verbose_name='내용'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='작성일'
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='수정일'
    )
    
    class Meta:
        db_table = 'comments'
        verbose_name = '댓글'
        verbose_name_plural = '댓글 목록'
        ordering = ['created_at']  # 댓글은 오래된 순
    
    def __str__(self):
        return f"{self.user.username}의 댓글 - {self.post.title}"