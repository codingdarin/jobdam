from rest_framework import status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate, get_user_model

from .serializers import (
    SignUpSerializer, 
    LoginSerializer, 
    ProfileSerializer,
    EmploymentSerializer
)

User = get_user_model()


@api_view(['POST'])
@permission_classes([AllowAny])
def signup(request):
    """
    회원가입
    POST /api/accounts/signup/
    """
    serializer = SignUpSerializer(data=request.data)
    
    if serializer.is_valid():
        user = serializer.save()
        
        # 토큰 생성
        token, created = Token.objects.get_or_create(user=user)
        
        return Response({
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'hammer_level': user.hammer_level,
            },
            'token': token.key
        }, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    """
    로그인
    POST /api/accounts/login/
    """
    serializer = LoginSerializer(data=request.data)
    
    if serializer.is_valid():
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']
        
        # 인증
        user = authenticate(username=username, password=password)
        
        if user:
            # 토큰 발급
            token, created = Token.objects.get_or_create(user=user)

            # 로그인 경험치 지급
            user.add_experience(3)

            return Response({
                'token': token.key,
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'hammer_level': user.hammer_level,
                    'onboarding_completed': user.onboarding_completed,
                }
            }, status=status.HTTP_200_OK)
        
        return Response({
            'error': '아이디 또는 비밀번호가 올바르지 않습니다.'
        }, status=status.HTTP_401_UNAUTHORIZED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    """
    로그아웃
    POST /api/accounts/logout/
    """
    try:
        # 토큰 삭제
        request.user.auth_token.delete()
        return Response({
            'message': '로그아웃되었습니다.'
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'error': str(e)
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH'])
@permission_classes([IsAuthenticated])
def profile(request):
    """
    프로필 조회/수정
    GET /api/accounts/profile/
    PUT /api/accounts/profile/
    """
    user = request.user
    
    if request.method == 'GET':
        serializer = ProfileSerializer(user)
        return Response(serializer.data)
    
    elif request.method in ['PUT', 'PATCH']:
        serializer = ProfileSerializer(
            user, 
            data=request.data, 
            partial=(request.method == 'PATCH')
        )
        
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def employment_success(request):
    """
    취업 성공 처리
    POST /api/accounts/employment/
    """
    serializer = EmploymentSerializer(
        request.user,
        data={'is_employed': True},
        partial=True
    )

    if serializer.is_valid():
        user = serializer.save()
        return Response({
            'message': '축하합니다! 벽을 부수셨습니다! 🎉',
            'hammer_level': user.hammer_level,
            'experience': user.experience,
            'is_employed': user.is_employed
        })

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def complete_onboarding(request):
    """
    온보딩 완료 처리
    PATCH /api/accounts/onboarding/
    """
    user = request.user
    user.onboarding_completed = True
    user.save()

    return Response({
        'message': '온보딩이 완료되었습니다.',
        'onboarding_completed': user.onboarding_completed
    }, status=status.HTTP_200_OK)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_account(request):
    """
    회원 탈퇴
    DELETE /api/accounts/delete/
    """
    import requests
    from allauth.socialaccount.models import SocialAccount

    user = request.user

    # 비밀번호 확인 (선택적 - 보안 강화)
    password = request.data.get('password')

    # 소셜 로그인 사용자는 비밀번호 없을 수 있음
    if user.has_usable_password() and password:
        if not user.check_password(password):
            return Response({
                'error': '비밀번호가 올바르지 않습니다.'
            }, status=status.HTTP_400_BAD_REQUEST)

    # 사용자명 저장 (삭제 전)
    username = user.username

    # 소셜 계정 연동 해제 (카카오, 구글 등)
    try:
        social_accounts = SocialAccount.objects.filter(user=user)

        for social_account in social_accounts:
            provider = social_account.provider

            if provider == 'kakao':
                # 카카오 연동 해제
                access_token = social_account.socialtoken_set.first()

                if access_token:
                    headers = {'Authorization': f'Bearer {access_token.token}'}
                    response = requests.post('https://kapi.kakao.com/v1/user/unlink', headers=headers)

            elif provider == 'google':
                # 구글은 자동으로 토큰이 만료되므로 별도 처리 불필요
                pass
    except Exception as e:
        # 소셜 연동 해제 실패해도 계정 삭제는 진행
        pass

    # 토큰 삭제
    try:
        user.auth_token.delete()
    except (AttributeError, Exception):
        # 토큰이 없거나 이미 삭제된 경우
        pass

    # 사용자 계정 삭제 (CASCADE로 관련 데이터도 함께 삭제됨)
    user.delete()

    return Response({
        'message': f'{username}님의 계정이 삭제되었습니다.'
    }, status=status.HTTP_200_OK)


class UserDetailView(generics.RetrieveAPIView):
    """
    특정 사용자 정보 조회 (커뮤니티용)
    GET /api/accounts/users/{user_id}/
    """
    queryset = User.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [AllowAny]