"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # API 엔드포인트
    path('api/accounts/', include('accounts.urls')),
    path('api/policies/', include('policies.urls')),
    path('api/community/', include('community.urls')),

    # dj-rest-auth 인증 API (로그인, 로그아웃, 비밀번호 변경 등)
    path('api/auth/', include('dj_rest_auth.urls')),

    # dj-rest-auth 회원가입 API
    path('api/auth/registration/', include('dj_rest_auth.registration.urls')),

    # allauth 소셜 로그인 - 기본 URL
    path('accounts/', include('allauth.socialaccount.urls')),

    # allauth 소셜 로그인 - Provider별 URL
    path('accounts/', include('allauth.socialaccount.providers.kakao.urls')),
    path('accounts/', include('allauth.socialaccount.providers.google.urls')),

    # 소셜 로그인 후 리디렉션 처리
    path('accounts/profile/', __import__('accounts.social_views', fromlist=['social_login_redirect']).social_login_redirect, name='social_profile'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
# 업로드한 파일들을 개발 서버에서 접근 가능하게 해주기
