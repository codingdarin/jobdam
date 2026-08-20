from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.conf import settings
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from urllib.parse import urlencode
import logging

logger = logging.getLogger(__name__)
User = get_user_model()


class CustomSocialAccountAdapter(DefaultSocialAccountAdapter):
    """소셜 로그인 성공 시 토큰을 생성하여 프론트엔드로 리디렉션"""

    def populate_user(self, request, sociallogin, data):
        """
        소셜 로그인 시 사용자 정보를 설정
        카카오/구글에서 받은 정보로 username과 기타 필드 설정
        """
        user = super().populate_user(request, sociallogin, data)

        # 소셜 계정 provider 확인
        provider = sociallogin.account.provider
        extra_data = sociallogin.account.extra_data

        logger.info(f"Social login provider: {provider}")
        logger.info(f"Extra data: {extra_data}")

        if provider == 'kakao':
            # 카카오에서 제공하는 정보 추출
            kakao_account = extra_data.get('kakao_account', {})

            # 카카오 고유 ID를 username으로 사용
            kakao_id = extra_data.get('id')
            if kakao_id:
                user.username = f"kakao_{kakao_id}"

            # 이메일 설정 (있는 경우)
            email = kakao_account.get('email', '')
            if email:
                user.email = email

        elif provider == 'google':
            # 구글에서 제공하는 정보 추출
            email = extra_data.get('email', '')

            # 구글 고유 ID를 username으로 사용
            google_id = extra_data.get('sub') or extra_data.get('id')
            if google_id:
                user.username = f"google_{google_id}"

            if email:
                user.email = email

        logger.info(f"Populated user: {user.username}, {user.email}")
        return user

    def get_login_redirect_url(self, request):
        """
        로그인 성공 후 리디렉션 URL을 커스터마이즈
        토큰을 URL 파라미터로 포함
        """
        logger.info(f"CustomSocialAccountAdapter.get_login_redirect_url called for user: {request.user}")

        # 현재 로그인한 사용자의 토큰 가져오기 또는 생성
        token, created = Token.objects.get_or_create(user=request.user)
        logger.info(f"Token created: {created}, Token: {token.key}")

        # 프론트엔드 콜백 URL에 토큰 파라미터 추가
        params = urlencode({
            'token': token.key,
            'username': request.user.username,
        })

        callback_url = f"{settings.FRONTEND_URL}/auth/social/callback"
        redirect_url = f"{callback_url}?{params}"
        logger.info(f"Redirecting to: {redirect_url}")

        return redirect_url
