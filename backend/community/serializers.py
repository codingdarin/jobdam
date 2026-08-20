from rest_framework import serializers
from .models import Post, Comment


class CommentSerializer(serializers.ModelSerializer):
    """
    댓글 시리얼라이저
    """
    user = serializers.SerializerMethodField()
    is_author = serializers.SerializerMethodField()
    
    class Meta:
        model = Comment
        fields = [
            'id', 'post', 'user', 'content',
            'is_author', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'post', 'user', 'created_at', 'updated_at']
    
    def get_user(self, obj):
        """작성자 정보"""
        return {
            'id': obj.user.id,
            'username': obj.user.username,
            'hammer_level': obj.user.hammer_level
        }
    
    def get_is_author(self, obj):
        """작성자 본인 확인"""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.user == request.user
        return False


class PostListSerializer(serializers.ModelSerializer):
    """
    게시글 목록 시리얼라이저 (간단한 정보)
    """
    user = serializers.SerializerMethodField()
    comment_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Post
        fields = [
            'id', 'title', 'category', 'user',
            'view_count', 'comment_count',
            'created_at'
        ]
    
    def get_user(self, obj):
        """작성자 정보"""
        return {
            'id': obj.user.id,
            'username': obj.user.username,
            'hammer_level': obj.user.hammer_level
        }


class PostDetailSerializer(serializers.ModelSerializer):
    """
    게시글 상세 시리얼라이저
    """
    user = serializers.SerializerMethodField()
    is_author = serializers.SerializerMethodField()
    comment_count = serializers.IntegerField(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    
    class Meta:
        model = Post
        fields = [
            'id', 'title', 'content', 'category',
            'image', 'user', 'is_author',
            'view_count', 'comment_count', 'comments',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'user', 'view_count', 'created_at', 'updated_at']
    
    def get_user(self, obj):
        """작성자 정보"""
        return {
            'id': obj.user.id,
            'username': obj.user.username,
            'hammer_level': obj.user.hammer_level,
            'is_employed': obj.user.is_employed
        }
    
    def get_is_author(self, obj):
        """작성자 본인 확인"""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.user == request.user
        return False


class PostCreateSerializer(serializers.ModelSerializer):
    """
    게시글 작성 시리얼라이저
    """
    
    class Meta:
        model = Post
        fields = ['title', 'content', 'category', 'image']
    
    def create(self, validated_data):
        """게시글 작성 시 경험치 지급"""
        post = super().create(validated_data)
        post.user.add_experience(5)  # 게시글 작성 경험치
        return post


class PostUpdateSerializer(serializers.ModelSerializer):
    """
    게시글 수정 시리얼라이저
    """
    
    class Meta:
        model = Post
        fields = ['title', 'content', 'category', 'image']