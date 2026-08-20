from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    # 인증
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),

    # 프로필
    path('profile/', views.profile, name='profile'),

    # 회원 탈퇴
    path('delete/', views.delete_account, name='delete-account'),

    # 취업 성공
    path('employment/', views.employment_success, name='employment'),

    # 온보딩
    path('onboarding/', views.complete_onboarding, name='complete-onboarding'),

    # 사용자 상세 (커뮤니티용)
    path('users/<int:pk>/', views.UserDetailView.as_view(), name='user-detail'),
]