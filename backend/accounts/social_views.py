from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.conf import settings
from rest_framework.authtoken.models import Token
from urllib.parse import urlencode


@login_required
def social_login_redirect(request):
    """
    소셜 로그인 성공 후 /accounts/profile/로 리디렉션될 때
    토큰을 생성하여 프론트엔드로 리디렉션
    """
    # 현재 로그인한 사용자의 토큰 가져오기 또는 생성
    token, created = Token.objects.get_or_create(user=request.user)

    # 프론트엔드 콜백 URL에 토큰 파라미터 추가
    params = urlencode({
        'token': token.key,
        'username': request.user.username,
    })

    callback_url = f"{settings.FRONTEND_URL}/auth/social/callback"
    redirect_url = f"{callback_url}?{params}"

    return redirect(redirect_url)
