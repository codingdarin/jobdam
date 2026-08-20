from django.urls import path
from . import views

app_name = 'polices'

urlpatterns = [
    # 정책 목록/상세
    path('', views.PolicyListView.as_view(), name='policy-list'),
    path('<int:pk>/', views.PolicyDetailView.as_view(), name='policy-detail'),
    
    # 추천
    path('recommend/', views.recommend_policies, name='recommend'),
    path('ai-recommend/', views.ai_recommend_policies, name='ai-recommend'),
    
    # 북마크
    path('<int:policy_id>/bookmark/', views.bookmark_policy, name='bookmark'),
    path('bookmarks/', views.bookmark_list, name='bookmark-list'),
    
    # 후기
    path('<int:policy_id>/reviews/', views.review_list_create, name='review-list-create'),
    path('reviews/<int:review_id>/', views.review_detail, name='review-detail'),
    path('reviews/<int:review_id>/like/', views.review_like, name='review-like'),
    path('my-reviews/', views.my_reviews, name='my-reviews'),
    
    # API 동기화 (관리자용)
    path('sync/', views.sync_external_policies, name='sync-policies'),
    
    # 취업지원기관
    path('job-centers/', views.job_center_list, name='job-center-list'),
    path('job-centers/nearby/', views.job_center_nearby, name='job-center-nearby'),
    path('job-centers/route/', views.get_route, name='job-center-route'),
    path('job-centers/<int:center_id>/', views.job_center_detail, name='job-center-detail'),

    # 채용공고
    path('jobs/', views.JobListView.as_view(), name='job-list'),
    path('jobs/<int:pk>/', views.JobDetailView.as_view(), name='job-detail'),
    path('jobs/recommend/', views.recommend_jobs, name='job-recommend'),
    path('jobs/ai-recommend/', views.ai_recommend_jobs, name='job-ai-recommend'),
    path('jobs/<int:job_id>/bookmark/', views.bookmark_job, name='job-bookmark'),
    path('job-bookmarks/', views.job_bookmark_list, name='job-bookmark-list'),
]