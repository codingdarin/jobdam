from rest_framework import status, generics, filters
from rest_framework.decorators import api_view, permission_classes, parser_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly, AllowAny
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.pagination import PageNumberPagination
from django.shortcuts import get_object_or_404
from django.db.models import Count, OuterRef, Subquery

from .models import Post, Comment
from .serializers import (
    PostListSerializer,
    PostDetailSerializer,
    PostCreateSerializer,
    PostUpdateSerializer,
    CommentSerializer
)

# Create your views here.



class CommunityPagination(PageNumberPagination):
    """커뮤니티 페이지네이션"""
    page_size = 15
    page_size_query_param = 'page_size'
    max_page_size = 50


class PostListView(generics.ListAPIView):
    """
    게시글 목록 조회
    GET /api/community/posts/

    Query Parameters:
    - category: success | question | info
    - search: 검색어 (제목, 내용)
    - ordering: -created_at | created_at | -view_count | -comment_count
    """
    serializer_class = PostListSerializer
    pagination_class = CommunityPagination
    permission_classes = [AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'view_count', 'comment_count']
    ordering = ['-created_at']

    def get_queryset(self):
        # 댓글 수 annotate 추가
        queryset = Post.objects.select_related('user').prefetch_related('comments').annotate(
            comment_count=Count('comments')
        )

        # 카테고리 필터
        category = self.request.query_params.get('category')
        if category:
            queryset = queryset.filter(category=category)

        # 내 게시글 필터
        my = self.request.query_params.get('my')
        if my == 'true' and self.request.user.is_authenticated:
            queryset = queryset.filter(user=self.request.user)

        return queryset


class PostDetailView(generics.RetrieveAPIView):
    """
    게시글 상세 조회
    GET /api/community/posts/{id}/
    """
    serializer_class = PostDetailSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Post.objects.select_related('user').prefetch_related('comments__user').annotate(
            comment_count=Count('comments')
        )

    def retrieve(self, request, *args, **kwargs):
        """조회수 증가"""
        instance = self.get_object()
        instance.increment_view_count()

        serializer = self.get_serializer(instance)
        return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
@parser_classes([MultiPartParser, FormParser])
def post_create(request):
    """
    게시글 작성
    POST /api/community/posts/
    Content-Type: multipart/form-data
    
    Request Body:
    - title: string
    - content: string
    - category: string
    - image: file (optional)
    """
    serializer = PostCreateSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
    
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
@parser_classes([MultiPartParser, FormParser])
def post_detail_actions(request, post_id):
    """
    게시글 수정/삭제
    PUT/PATCH /api/community/posts/{post_id}/
    DELETE /api/community/posts/{post_id}/
    """
    post = get_object_or_404(Post, id=post_id)
    
    # 작성자 본인 확인
    if post.user != request.user:
        return Response({
            'error': '권한이 없습니다.'
        }, status=status.HTTP_403_FORBIDDEN)
    
    if request.method == 'DELETE':
        post.delete()
        return Response(
            {'message': '게시글이 삭제되었습니다.'},
            status=status.HTTP_204_NO_CONTENT
        )
    
    # PUT or PATCH
    serializer = PostUpdateSerializer(
        post,
        data=request.data,
        partial=(request.method == 'PATCH')
    )
    
    if serializer.is_valid():
        serializer.save()
        # 상세 정보로 다시 반환
        detail_serializer = PostDetailSerializer(
            post,
            context={'request': request}
        )
        return Response(detail_serializer.data)
    
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# 댓글 관련 뷰
@api_view(['GET'])
def comment_list(request, post_id):
    """
    특정 게시글의 댓글 목록
    GET /api/community/posts/{post_id}/comments/
    """
    comments = Comment.objects.filter(post_id=post_id).select_related('user')
    serializer = CommentSerializer(
        comments,
        many=True,
        context={'request': request}
    )

    return Response({
        'count': comments.count(),
        'results': serializer.data
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def comment_create(request, post_id):
    """
    댓글 작성
    POST /api/community/posts/{post_id}/comments/
    
    Request Body:
    {
        "content": "댓글 내용"
    }
    """
    post = get_object_or_404(Post, id=post_id)
    
    serializer = CommentSerializer(
        data=request.data,
        context={'request': request}
    )
    
    if serializer.is_valid():
        comment = serializer.save(
            user=request.user,
            post=post
        )
        
        # 댓글 작성 경험치
        request.user.add_experience(3)
        
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
    
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def comment_detail(request, comment_id):
    """
    댓글 수정/삭제
    PUT/PATCH /api/community/comments/{comment_id}/
    DELETE /api/community/comments/{comment_id}/
    """
    comment = get_object_or_404(Comment, id=comment_id)
    
    # 작성자 본인 확인
    if comment.user != request.user:
        return Response({
            'error': '권한이 없습니다.'
        }, status=status.HTTP_403_FORBIDDEN)
    
    if request.method == 'DELETE':
        comment.delete()
        return Response(
            {'message': '댓글이 삭제되었습니다.'},
            status=status.HTTP_204_NO_CONTENT
        )
    
    # PUT or PATCH
    serializer = CommentSerializer(
        comment,
        data=request.data,
        partial=(request.method == 'PATCH'),
        context={'request': request}
    )
    
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_posts(request):
    """
    내가 작성한 게시글 목록
    GET /api/community/my-posts/
    """
    posts = Post.objects.filter(user=request.user).prefetch_related('comments').annotate(
        comment_count=Count('comments')
    )
    serializer = PostListSerializer(posts, many=True)

    return Response({
        'count': posts.count(),
        'results': serializer.data
    })