from django.urls import path
from . import views

app_name = 'community'

urlpatterns = [
    # 게시글
    path('posts/', views.PostListView.as_view(), name='post-list'),
    path('posts/<int:pk>/', views.PostDetailView.as_view(), name='post-detail'),
    path('posts/create/', views.post_create, name='post-create'),
    path('posts/<int:post_id>/actions/', views.post_detail_actions, name='post-actions'),
    path('my-posts/', views.my_posts, name='my-posts'),
    
    # 댓글
    path('posts/<int:post_id>/comments/', views.comment_list, name='comment-list'),
    path('posts/<int:post_id>/comments/create/', views.comment_create, name='comment-create'),
    path('comments/<int:comment_id>/', views.comment_detail, name='comment-detail'),
]