from rest_framework import status, generics, filters
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly, AllowAny
from rest_framework.pagination import PageNumberPagination
from django.db.models import Q, Avg, Count, Case, When, Value, IntegerField
from django.shortcuts import get_object_or_404
from datetime import datetime
import requests
import os
import re

from .models import Policy, Review, Bookmark, ReviewLike, JobSupportCenter, Job, JobBookmark
from .serializers import (
    PolicyListSerializer,
    PolicyDetailSerializer,
    ReviewSerializer,
    BookmarkSerializer,
    RecommendPolicySerializer,
    JobSupportCenterSerializer,
    JobListSerializer,
    JobDetailSerializer,
    JobBookmarkSerializer
)

# Create your views here.

class PolicyPagination(PageNumberPagination):
    """정책 목록 페이지네이션"""
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100


class PolicyListView(generics.ListAPIView):
    """
    정책 목록 조회
    GET /api/policies/
    
    Query Parameters:
    - policy_type: policy | job
    - category: employment | startup | training | job
    - region: 지역명
    - age: 나이 (사용자 나이로 필터링)
    - education: none | high | college | university
    - target_tag: neet | disabled | low_income | career_break
    - status: upcoming | ongoing | closed
    - search: 검색어 (제목, 내용, 기관명)
    - ordering: -application_start | -view_count | application_end
    """
    queryset = Policy.objects.all()
    serializer_class = PolicyListSerializer
    pagination_class = PolicyPagination
    permission_classes = [AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'content', 'organization']
    ordering_fields = ['application_start', 'view_count', 'application_end']
    ordering = ['-application_start']
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # 정책 타입 필터
        policy_type = self.request.query_params.get('policy_type')
        if policy_type:
            queryset = queryset.filter(policy_type=policy_type)
        
        # 카테고리 필터
        category = self.request.query_params.get('category')
        if category:
            queryset = queryset.filter(category=category)
        
        # 지역 필터 (콤마로 구분된 지역명 검색)
        region = self.request.query_params.get('region')
        if region:
            # 필터는 기존과 동일하게 적용하되, 결과를 우선순위로 정렬하기 위해
            # 단일 일치(콤마 없는 항목) > 다중 포함 일치(콤마 포함) > 전국 순으로 우선순위(priority) 값을 부여
            queryset = queryset.filter(
                Q(region__contains=region) | Q(region='전국')
            ).annotate(
                priority=Case(
                    # region 문자열에 해당 텍스트를 포함하고 ',' 문자가 없는 경우를 단일 매칭으로 간주
                    When(Q(region__contains=region) & ~Q(region__contains=','), then=Value(0)),
                    # region 문자열에 해당 텍스트를 포함하고 ',' 문자가 있는 경우 다중 포함
                    When(Q(region__contains=region) & Q(region__contains=','), then=Value(1)),
                    When(region='전국', then=Value(2)),
                    default=Value(3),
                    output_field=IntegerField()
                )
            )
        else:
            # region 파라미터가 없을 때는 우선순위 필드를 추가하지 않음
            pass
        
        # 나이 필터
        age = self.request.query_params.get('age')
        if age:
            try:
                age = int(age)
                queryset = queryset.filter(
                    Q(age_min__isnull=True) | Q(age_min__lte=age),
                    Q(age_max__isnull=True) | Q(age_max__gte=age)
                )
            except ValueError:
                pass
        
        # 학력 필터
        education = self.request.query_params.get('education')
        if education:
            queryset = queryset.filter(
                Q(education=education) | Q(education='none')
            )
        
        # 대상 태그 필터
        target_tag = self.request.query_params.get('target_tag')
        if target_tag:
            queryset = queryset.filter(target_tags__icontains=target_tag)
        
        # 상태 필터
        status_filter = self.request.query_params.get('status')
        if status_filter:
            today = datetime.now().date()
            
            if status_filter == 'upcoming':
                queryset = queryset.filter(application_start__gt=today)
            elif status_filter == 'ongoing':
                queryset = queryset.filter(
                    Q(application_end__isnull=True) |
                    Q(application_end__gte=today)
                ).exclude(application_start__gt=today)
            elif status_filter == 'closed':
                queryset = queryset.filter(application_end__lt=today)
        
        return queryset

    def filter_queryset(self, queryset):
        """
        필터 적용 후 정렬: 사용자가 ordering 파라미터를 넘기든 기본 정렬을 사용하든
        항상 먼저 `priority`로 정렬하도록 재정렬한다.
        """
        # 기본 필터 및 서치/ordering 필터 실행
        queryset = super().filter_queryset(queryset)

        # 요청된 정렬 파라미터를 확인하고 priority를 앞에 붙여서 최종 정렬 적용
        ordering_param = self.request.query_params.get('ordering')
        if ordering_param:
            parts = [p.strip() for p in ordering_param.split(',') if p.strip()]
            order_list = parts
        else:
            order_list = list(self.ordering)

        # NULL 값 처리를 위한 annotate
        wants_app_end = any('application_end' in p for p in order_list)
        wants_app_start = any('application_start' in p for p in order_list)

        if wants_app_end:
            queryset = queryset.annotate(
                app_null=Case(
                    When(application_end__isnull=True, then=Value(1)),
                    default=Value(0),
                    output_field=IntegerField()
                )
            )

        if wants_app_start:
            queryset = queryset.annotate(
                start_null=Case(
                    When(application_start__isnull=True, then=Value(1)),
                    default=Value(0),
                    output_field=IntegerField()
                )
            )

        # region 파라미터가 있으면 priority 필드를 앞에 붙여서 정렬 시 우선 적용
        if 'region' in self.request.query_params:
            try:
                if wants_app_end and wants_app_start:
                    return queryset.order_by('priority', 'start_null', 'app_null', *order_list)
                elif wants_app_end:
                    return queryset.order_by('priority', 'app_null', *order_list)
                elif wants_app_start:
                    return queryset.order_by('priority', 'start_null', *order_list)
                else:
                    return queryset.order_by('priority', *order_list)
            except Exception:
                return queryset

        # region 파라미터가 없으면 NULL 처리만 고려
        try:
            if wants_app_end and wants_app_start:
                return queryset.order_by('start_null', 'app_null', *order_list)
            elif wants_app_end:
                return queryset.order_by('app_null', *order_list)
            elif wants_app_start:
                return queryset.order_by('start_null', *order_list)
            else:
                return queryset.order_by(*order_list)
        except Exception:
            return queryset


class PolicyDetailView(generics.RetrieveAPIView):
    """
    정책 상세 조회
    GET /api/policies/{id}/
    """
    serializer_class = PolicyDetailSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        """후기 목록에 좋아요 개수 annotate"""
        return Policy.objects.prefetch_related(
            'reviews__user',
            'reviews__likes'
        )

    def retrieve(self, request, *args, **kwargs):
        """조회수 증가"""
        instance = self.get_object()
        instance.increment_view_count()

        serializer = self.get_serializer(instance)
        return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def recommend_policies(request):
    """
    추천 정책 조회 (Graceful Degradation)
    GET /api/policies/recommend/

    사용자 프로필 기반 추천 - 조건을 단계적으로 완화하여 최대한 추천
    """
    user = request.user
    user_age = user.age
    user_tags = user.target_tags
    today = datetime.now().date()

    # 이미 북마크한 정책 제외
    bookmarked_ids = user.bookmarks.values_list('policy_id', flat=True)

    # 진행 중인 정책 기본 쿼리셋
    base_queryset = Policy.objects.filter(
        Q(application_end__isnull=True) | Q(application_end__gte=today)
    ).exclude(id__in=bookmarked_ids)

    policies = []

    # === 1단계: 모든 조건 만족 (가장 정확한 매칭) ===
    if len(policies) < 10:
        strict_queryset = base_queryset.filter(
            Q(region__contains=user.region) | Q(region='전국')
        ).filter(
            Q(age_min__isnull=True) | Q(age_min__lte=user_age),
            Q(age_max__isnull=True) | Q(age_max__gte=user_age)
        ).filter(
            Q(education=user.education) | Q(education__isnull=True) | Q(education='none')
        )

        # 취약계층 태그가 있으면 우선 추천 (하지만 필수 아님)
        if user_tags:
            tag_query = Q(target_tags='')  # 빈 태그도 포함
            for tag in user_tags:
                tag_query |= Q(target_tags__icontains=tag)
            strict_queryset = strict_queryset.filter(tag_query)

        policies.extend(list(strict_queryset[:10]))

    # === 2단계: 학력 조건 완화 ===
    if len(policies) < 10:
        relaxed_queryset = base_queryset.filter(
            Q(region__contains=user.region) | Q(region='전국')
        ).filter(
            Q(age_min__isnull=True) | Q(age_min__lte=user_age),
            Q(age_max__isnull=True) | Q(age_max__gte=user_age)
        ).exclude(id__in=[p.id for p in policies])

        policies.extend(list(relaxed_queryset[:10 - len(policies)]))

    # === 3단계: 나이 조건도 완화 ===
    if len(policies) < 10:
        more_relaxed_queryset = base_queryset.filter(
            Q(region__contains=user.region) | Q(region='전국')
        ).exclude(id__in=[p.id for p in policies])

        policies.extend(list(more_relaxed_queryset[:10 - len(policies)]))

    # === 4단계: 지역만 맞으면 OK (전국 정책 포함) ===
    if len(policies) < 10:
        fallback_queryset = base_queryset.exclude(
            id__in=[p.id for p in policies]
        )

        policies.extend(list(fallback_queryset[:10 - len(policies)]))

    # 추천 이유 생성
    results = []
    for policy in policies[:10]:
        policy_data = RecommendPolicySerializer(policy).data

        reasons = []

        # 지역 매칭
        if user.region in policy.region or policy.region == '전국':
            if policy.region == '전국':
                reasons.append("전국 대상 정책")
            else:
                reasons.append(f"거주지역({user.region}) 해당")

        # 취약계층 태그 매칭
        if user_tags and policy.target_tags:
            matching_tags = [tag for tag in user_tags if tag in policy.target_tags]
            if matching_tags:
                tag_names = {
                    'neet': 'NEET',
                    'disabled': '장애인',
                    'low_income': '저소득층',
                    'career_break': '경력단절'
                }
                tag_str = ', '.join([tag_names.get(t, t) for t in matching_tags])
                reasons.append(f"대상 조건({tag_str}) 충족")

        # 나이 매칭
        if (policy.age_min is None or policy.age_min <= user_age) and            (policy.age_max is None or policy.age_max >= user_age):
            reasons.append("나이 조건 충족")

        # 학력 매칭
        if policy.education in [user.education, 'none', None]:
            if policy.education == user.education:
                reasons.append("학력 조건 일치")

        policy_data['reason'] = ' / '.join(reasons) if reasons else "추천 정책"
        results.append(policy_data)

    return Response({
        'count': len(results),
        'results': results
    })




@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ai_recommend_policies(request):
    """
    AI 기반 정책 추천
    GET /api/policies/ai-recommend/

    GPT-5-nano를 사용하여 사용자 프로필 기반 정책 추천
    """
    user = request.user
    user_age = user.age
    user_tags = user.target_tags
    today = datetime.now().date()

    # 1. 완화된 규칙 기반 필터링으로 후보 정책 추출
    bookmarked_ids = user.bookmarks.values_list('policy_id', flat=True)
    
    # 진행 중인 정책 기본 쿼리셋
    base_queryset = Policy.objects.filter(
        Q(application_end__isnull=True) | Q(application_end__gte=today)
    ).exclude(id__in=bookmarked_ids)

    # 지역과 나이만 필터링 (너무 엄격하지 않게)
    queryset = base_queryset.filter(
        Q(region__contains=user.region) | Q(region='전국')
    ).filter(
        Q(age_min__isnull=True) | Q(age_min__lte=user_age),
        Q(age_max__isnull=True) | Q(age_max__gte=user_age)
    )

    # 후보가 없으면 지역만 필터링
    candidate_policies = list(queryset[:10])
    if len(candidate_policies) < 5:
        queryset = base_queryset.filter(
            Q(region__contains=user.region) | Q(region='전국')
        )
        candidate_policies = list(queryset[:20])
    
    # 그래도 없으면 진행 중인 모든 정책
    if len(candidate_policies) < 5:
        candidate_policies = list(base_queryset[:10])

    if not candidate_policies:
        return Response({
            'message': '추천 가능한 정책이 없습니다.',
            'count': 0,
            'results': []
        })

    # 2. AI 추천 시도
    gms_api_key = os.environ.get('GMS_API_KEY', '')


    if not gms_api_key:
        # GMS API 키가 없으면 규칙 기반으로 폴백
        return _fallback_to_rule_based(candidate_policies, user)

    try:
        # 사용자 프로필 정보
        user_profile = {
            'region': user.region,
            'age': user_age,
            'education': user.education,
            'target_tags': user_tags,
            'interests': user.interests if hasattr(user, 'interests') else [],
            'bio': user.bio if hasattr(user, 'bio') and user.bio else ''
        }

        # 정책 정보 요약 (간결하게)
        policies_summary = []
        for idx, policy in enumerate(candidate_policies[:15], 1):  # 토큰 제한으로 15개만
            # 내용을 60자로 제한
            content = policy.content[:60] + '...' if (policy.content and len(policy.content) > 60) else (policy.content or '')

            summary = f"[{policy.id}] {policy.title}"
            if content:
                summary += f" - {content}"
            if policy.category:
                summary += f" ({policy.category})"

            policies_summary.append(summary)

        policies_text = '\n'.join(policies_summary)

        # GPT 프롬프트 생성 (간소화 버전)
        system_prompt = """청년 정책 추천 전문가입니다. 사용자의 자기소개와 상황에 가장 적합한 정책을 추천하세요.

핵심 고려사항:
- 자기소개 키워드 분석 (교육, 일자리, 창업, 생활비, 재택근무 등)
- 나이, 지역, 학력, 취약계층 여부
- 정책과 사용자 니즈의 매칭도"""

        user_info_parts = [
            f"지역: {user_profile['region']}, 나이: {user_profile['age']}세, 학력: {user_profile['education']}"
        ]

        if user_profile['target_tags']:
            tags_korean = {
                'neet': '니트족',
                'disabled': '장애인',
                'low_income': '저소득층',
                'career_break': '경력단절'
            }
            tag_labels = [tags_korean.get(tag, tag) for tag in user_profile['target_tags']]
            user_info_parts.append(f"해당사항: {', '.join(tag_labels)}")

        if user_profile['interests']:
            user_info_parts.append(f"관심분야: {', '.join(user_profile['interests'])}")

        if user_profile['bio']:
            user_info_parts.append(f"자기소개: {user_profile['bio']}")

        user_info = '\n'.join(user_info_parts)

        user_prompt = f"""사용자:
{user_info}

정책 목록:
{policies_text}

위 사용자에게 가장 적합한 정책 5개를 추천하고, 각 정책마다 추천 이유를 한 줄로 작성하세요.
자기소개의 키워드("국비 교육", "재택근무" 등)를 중점 분석하세요.

출력 형식 (반드시 준수):
[정책ID]: 추천 이유 (간결하게 1줄)

예:
[123]: 자기소개의 "프로그래밍 국비 교육" 니즈에 부합하는 IT 무료 교육 프로그램
[456]: 저소득층 생활비 지원으로 "학원비 부담" 해결 가능"""

        # GMS API 호출 (OpenAI 호환)
        gms_url = 'https://gms.ssafy.io/gmsapi/api.openai.com/v1/chat/completions'
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {gms_api_key}'
        }
        payload = {
            'model': 'gpt-5-nano',
            'messages': [
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': user_prompt}
            ]
        }

        
        response = requests.post(gms_url, json=payload, headers=headers, timeout=30)
        
        
        response.raise_for_status()

        ai_response = response.json()
        ai_content = ai_response.get('choices', [{}])[0].get('message', {}).get('content', '')

        if not ai_content:
            return _fallback_to_rule_based(candidate_policies, user)

        # AI 응답 파싱
        recommended_policies = _parse_ai_recommendations(ai_content, candidate_policies, user)

        return Response({
            'count': len(recommended_policies),
            'results': recommended_policies,
            'ai_powered': True
        })

    except Exception as e:
        # AI 실패 시 규칙 기반으로 폴백
        import traceback
        return _fallback_to_rule_based(candidate_policies, user)


def _fallback_to_rule_based(policies, user):
    """AI 실패 시 규칙 기반 추천으로 폴백"""
    results = []
    for policy in policies[:5]:
        policy_data = RecommendPolicySerializer(policy).data

        reasons = []
        if policy.region == user.region:
            reasons.append(f"거주지역({user.region})과 일치")

        user_tags = user.target_tags
        if user_tags:
            matching_tags = [tag for tag in user_tags if tag in policy.target_tags]
            if matching_tags:
                tag_names = {
                    'neet': 'NEET',
                    'disabled': '장애인',
                    'low_income': '저소득층',
                    'career_break': '경력단절'
                }
                tag_str = ', '.join([tag_names.get(t, t) for t in matching_tags])
                reasons.append(f"대상 조건({tag_str})에 해당")

        if policy.education == user.education:
            reasons.append("학력 조건 충족")

        policy_data['reason'] = ' / '.join(reasons) if reasons else "나이 및 기본 조건 충족"
        results.append(policy_data)

    return Response({
        'count': len(results),
        'results': results,
        'ai_powered': False
    })


def _parse_ai_recommendations(ai_content, candidate_policies, user):
    """AI 응답에서 정책 ID와 추천 이유 추출"""
    import re

    recommended = []
    policy_dict = {p.id: p for p in candidate_policies}

    # "1. [123]: 이유" 또는 "1. 123: 이유" 형식 파싱
    lines = ai_content.strip().split('\n')
    for line in lines[:5]:
        # 정책 ID 추출
        match = re.search(r'\[?(\d+)\]?\s*:\s*(.+)', line)
        if match:
            policy_id = int(match.group(1))
            reason = match.group(2).strip()

            if policy_id in policy_dict:
                policy = policy_dict[policy_id]
                policy_data = RecommendPolicySerializer(policy).data
                policy_data['reason'] = reason
                recommended.append(policy_data)

    # 파싱 실패 시 상위 5개 반환
    if not recommended:
        for policy in candidate_policies[:5]:
            policy_data = RecommendPolicySerializer(policy).data
            policy_data['reason'] = "AI 추천 선정"
            recommended.append(policy_data)

    return recommended


# 북마크 관련 뷰
@api_view(['POST', 'DELETE'])
@permission_classes([IsAuthenticated])
def bookmark_policy(request, policy_id):
    """
    북마크 추가
    POST /api/policies/{policy_id}/bookmark/
    """
    if request.method == 'POST':
        policy = get_object_or_404(Policy, id=policy_id)
        
        # 이미 북마크 되어있는지 확인
        bookmark, created = Bookmark.objects.get_or_create(
            user=request.user,
            policy=policy
        )
        
        if created:
            return Response({
                'message': '북마크되었습니다.'
            }, status=status.HTTP_201_CREATED)
        else:
            return Response({
                'message': '이미 북마크된 정책입니다.'
            }, status=status.HTTP_200_OK)
    
    elif request.method == 'DELETE':
        """
        북마크 취소
        DELETE /api/policies/{policy_id}/bookmark/
        """
        bookmark = get_object_or_404(
            Bookmark,
            user=request.user,
            policy_id=policy_id
        )
        
        bookmark.delete()
        
        return Response({
            'message': '북마크가 취소되었습니다.'
        }, status=status.HTTP_204_NO_CONTENT)



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def bookmark_list(request):
    """
    내 북마크 목록
    GET /api/bookmarks/
    """
    bookmarks = Bookmark.objects.filter(user=request.user).select_related('policy')
    serializer = BookmarkSerializer(bookmarks, many=True)

    return Response({
        'count': bookmarks.count(),
        'results': serializer.data
    })


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticatedOrReadOnly])
def review_list_create(request, policy_id):
    """
    후기 목록 조회 및 작성
    GET /api/policies/{policy_id}/reviews/ - 후기 목록
    POST /api/policies/{policy_id}/reviews/ - 후기 작성
    """
    policy = get_object_or_404(Policy, id=policy_id)

    if request.method == 'GET':
        # 후기 목록 조회 (좋아요 개수 포함)
        reviews = Review.objects.filter(policy_id=policy_id).select_related('user').annotate(
            like_count=Count('likes')
        )
        serializer = ReviewSerializer(
            reviews,
            many=True,
            context={'request': request}
        )

        # 평균 평점 계산
        avg_rating = reviews.aggregate(Avg('rating'))['rating__avg']

        return Response({
            'count': reviews.count(),
            'average_rating': round(avg_rating, 1) if avg_rating else None,
            'results': serializer.data
        })

    elif request.method == 'POST':
        # 후기 작성 (인증 필요)
        # 중복 작성 방지 - 같은 정책에 이미 후기를 작성했는지 확인
        if Review.objects.filter(user=request.user, policy=policy).exists():
            return Response(
                {'error': '이미 이 정책에 후기를 작성하셨습니다.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        serializer = ReviewSerializer(
            data=request.data,
            context={'request': request}
        )

        if serializer.is_valid():
            serializer.save(
                user=request.user,
                policy=policy
            )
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
def review_detail(request, review_id):
    """
    후기 수정/삭제
    PUT/PATCH /api/reviews/{review_id}/
    DELETE /api/reviews/{review_id}/
    """
    review = get_object_or_404(Review, id=review_id)

    # 작성자 본인 확인
    if review.user != request.user:
        return Response({
            'error': '권한이 없습니다.'
        }, status=status.HTTP_403_FORBIDDEN)

    if request.method == 'DELETE':
        review.delete()
        return Response(
            status=status.HTTP_204_NO_CONTENT
        )

    # PUT or PATCH
    serializer = ReviewSerializer(
        review,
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


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def review_like(request, review_id):
    """
    후기 '도움이 돼요' 토글
    POST /api/policies/reviews/{review_id}/like/

    이미 좋아요를 눌렀으면 취소, 아니면 추가
    """
    review = get_object_or_404(Review, id=review_id)

    # 이미 좋아요를 눌렀는지 확인
    like = ReviewLike.objects.filter(user=request.user, review=review).first()

    if like:
        # 좋아요 취소
        like.delete()
        is_liked = False
        message = '도움이 돼요를 취소했습니다.'
    else:
        # 좋아요 추가
        ReviewLike.objects.create(user=request.user, review=review)
        is_liked = True
        message = '도움이 돼요를 눌렀습니다.'

    # 현재 좋아요 개수 계산
    like_count = ReviewLike.objects.filter(review=review).count()

    return Response({
        'message': message,
        'is_liked': is_liked,
        'like_count': like_count
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_reviews(request):
    """
    내가 작성한 후기 목록
    GET /api/policies/my-reviews/
    """
    reviews = Review.objects.filter(user=request.user).select_related('policy').annotate(
        like_count=Count('likes')
    ).order_by('-created_at')

    serializer = ReviewSerializer(
        reviews,
        many=True,
        context={'request': request}
    )

    return Response({
        'count': reviews.count(),
        'results': serializer.data
    })


# API 동기화 (관리자용)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def sync_external_policies(request):
    """
    외부 API 동기화
    POST /api/policies/sync/
    
    관리자만 실행 가능
    """
    if not request.user.is_staff:
        return Response({
            'error': '관리자 권한이 필요합니다.'
        }, status=status.HTTP_403_FORBIDDEN)
    
    from .services import sync_policies_from_api
    
    stats = sync_policies_from_api()
    
    return Response({
        'message': 'API 동기화가 완료되었습니다.',
        'stats': stats
    })


# 취업지원기관 관련 뷰
@api_view(['GET'])
@permission_classes([AllowAny])
def job_center_list(request):
    """
    취업지원기관 전체 목록
    GET /api/job-centers/
    """
    centers = JobSupportCenter.objects.all()
    serializer = JobSupportCenterSerializer(centers, many=True)
    
    return Response({
        'count': centers.count(),
        'results': serializer.data
    })


@api_view(['GET'])
@permission_classes([AllowAny])
def job_center_nearby(request):
    """
    근처 취업지원기관 검색
    GET /api/job-centers/nearby/?lat=37.5&lng=127.0&radius=5000
    
    Query Parameters:
    - lat: 위도 (필수)
    - lng: 경도 (필수)
    - radius: 반경 (미터, 기본값: 5000)
    """
    from math import radians, sin, cos, sqrt, atan2
    
    # 파라미터 추출
    try:
        user_lat = float(request.query_params.get('lat'))
        user_lng = float(request.query_params.get('lng'))
    except (TypeError, ValueError):
        return Response({
            'error': 'lat과 lng 파라미터가 필요합니다.'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    radius = int(request.query_params.get('radius', 5000))  # 기본 5km
    
    # 모든 취업지원기관 가져오기
    all_centers = JobSupportCenter.objects.all()
    
    # 거리 계산 및 필터링
    nearby_centers = []
    for center in all_centers:
        # Haversine formula로 거리 계산
        R = 6371000  # 지구 반지름 (미터)
        
        lat1 = radians(user_lat)
        lon1 = radians(user_lng)
        lat2 = radians(float(center.latitude))
        lon2 = radians(float(center.longitude))
        
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        
        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
        c = 2 * atan2(sqrt(a), sqrt(1-a))
        
        distance = R * c
        
        # 반경 내에 있으면 추가
        if distance <= radius:
            nearby_centers.append({
                'center': center,
                'distance': round(distance, 2)
            })
    
    # 거리순 정렬
    nearby_centers.sort(key=lambda x: x['distance'])
    
    # Serializer에 context 전달 (거리 계산용)
    serializer = JobSupportCenterSerializer(
        [item['center'] for item in nearby_centers],
        many=True,
        context={'user_lat': user_lat, 'user_lng': user_lng}
    )
    
    return Response({
        'count': len(nearby_centers),
        'user_location': {
            'latitude': user_lat,
            'longitude': user_lng
        },
        'radius': radius,
        'results': serializer.data
    })


@api_view(['GET'])
@permission_classes([AllowAny])
def job_center_detail(request, center_id):
    """
    취업지원기관 상세 조회
    GET /api/job-centers/{center_id}/
    """
    center = get_object_or_404(JobSupportCenter, id=center_id)
    serializer = JobSupportCenterSerializer(center)

    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([AllowAny])
def get_route(request):
    """
    Kakao Mobility API 경로 찾기 프록시
    GET /api/job-centers/route/?origin_lat=37.5&origin_lng=127.0&dest_lat=37.5&dest_lng=127.1

    Query Parameters:
    - origin_lat: 출발지 위도 (필수)
    - origin_lng: 출발지 경도 (필수)
    - dest_lat: 목적지 위도 (필수)
    - dest_lng: 목적지 경도 (필수)
    """
    import requests
    import os

    # 파라미터 추출
    try:
        origin_lat = float(request.query_params.get('origin_lat'))
        origin_lng = float(request.query_params.get('origin_lng'))
        dest_lat = float(request.query_params.get('dest_lat'))
        dest_lng = float(request.query_params.get('dest_lng'))
    except (TypeError, ValueError):
        return Response({
            'error': 'origin_lat, origin_lng, dest_lat, dest_lng 파라미터가 필요합니다.'
        }, status=status.HTTP_400_BAD_REQUEST)

    # Kakao REST API 키
    kakao_rest_api_key = os.environ.get('KAKAO_REST_API_KEY', '')

    if not kakao_rest_api_key:
        return Response({
            'error': 'Kakao REST API 키가 설정되지 않았습니다.'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    # Kakao Mobility API 호출
    try:
        url = f'https://apis-navi.kakaomobility.com/v1/directions?origin={origin_lng},{origin_lat}&destination={dest_lng},{dest_lat}&priority=RECOMMEND'
        headers = {
            'Authorization': f'KakaoAK {kakao_rest_api_key}',
            'Content-Type': 'application/json'
        }

        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code == 200:
            return Response(response.json())
        else:
            return Response({
                'error': f'Kakao API 오류: {response.status_code}',
                'detail': response.text
            }, status=response.status_code)

    except Exception as e:
        return Response({
            'error': '경로 검색 중 오류가 발생했습니다.',
            'detail': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# 채용공고 관련 뷰
class JobPagination(PageNumberPagination):
    """채용공고 페이지네이션"""
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100


class JobListView(generics.ListAPIView):
    """
    채용공고 목록 조회
    GET /api/jobs/

    Query Parameters:
    - employment_type: 상용직 | 계약직 등
    - search: 검색어 (회사명, 직종명)
    - ordering: -posted_date | -view_count | posted_date
    """
    queryset = Job.objects.all()
    serializer_class = JobListSerializer
    pagination_class = JobPagination
    permission_classes = [AllowAny]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['company_name', 'job_title', 'address']
    ordering_fields = ['posted_date', 'view_count']
    ordering = ['-posted_date']

    def get_queryset(self):
        queryset = super().get_queryset()

        # API 출처 필터 (장애인 채용공고 vs 어르신 채용공고)
        api_source = self.request.query_params.get('api_source')
        if api_source:
            queryset = queryset.filter(api_source=api_source)

        # 고용형태 필터
        employment_type = self.request.query_params.get('employment_type')
        if employment_type:
            queryset = queryset.filter(employment_type=employment_type)

        # 지역 필터
        region = self.request.query_params.get('region')
        if region:
            queryset = queryset.filter(address__contains=region)

        return queryset


class JobDetailView(generics.RetrieveAPIView):
    """
    채용공고 상세 조회
    GET /api/jobs/{id}/
    """
    queryset = Job.objects.all()
    serializer_class = JobDetailSerializer
    permission_classes = [AllowAny]

    def retrieve(self, request, *args, **kwargs):
        """조회수 증가"""
        instance = self.get_object()
        instance.increment_view_count()

        serializer = self.get_serializer(instance)
        return Response(serializer.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def recommend_jobs(request):
    """
    추천 채용공고 조회 (규칙 기반)
    GET /api/policies/jobs/recommend/

    사용자 프로필 기반 추천 - 조건을 단계적으로 완화하여 최대 10개 추천
    """
    user = request.user
    user_region = user.region
    user_education = user.education

    # 기본 쿼리셋
    base_queryset = Job.objects.all()

    jobs = []

    # === 1단계: 지역 + 학력 매칭 ===
    if len(jobs) < 10:
        strict_queryset = base_queryset.filter(
            address__contains=user_region
        ).filter(
            Q(required_education__isnull=True) |
            Q(required_education='') |
            Q(required_education='무관') |
            Q(required_education__contains=user_education)
        )
        jobs.extend(list(strict_queryset[:10]))

    # === 2단계: 지역만 매칭 (학력 무관) ===
    if len(jobs) < 10:
        region_queryset = base_queryset.filter(
            address__contains=user_region
        ).exclude(id__in=[j.id for j in jobs])
        remaining = 10 - len(jobs)
        jobs.extend(list(region_queryset[:remaining]))

    # === 3단계: 전국 채용공고 (최신순) ===
    if len(jobs) < 10:
        general_queryset = base_queryset.exclude(
            id__in=[j.id for j in jobs]
        ).order_by('-posted_date')
        remaining = 10 - len(jobs)
        jobs.extend(list(general_queryset[:remaining]))

    # 결과 직렬화 및 추천 이유 추가
    results = []
    for job in jobs[:10]:
        job_data = JobListSerializer(job).data

        reasons = []

        # 지역 매칭
        if user_region in job.address:
            reasons.append(f"거주지역({user_region}) 채용")

        # 학력 매칭
        if job.required_education:
            if '무관' in job.required_education or not job.required_education:
                reasons.append("학력 무관")
            elif user_education in job.required_education:
                reasons.append("학력 조건 충족")

        # 고용 형태
        if job.employment_type:
            reasons.append(f"{job.employment_type}")

        job_data['reason'] = ' / '.join(reasons) if reasons else "새로운 채용공고"
        results.append(job_data)

    return Response({
        'count': len(results),
        'results': results
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def ai_recommend_jobs(request):
    """
    AI 기반 채용공고 추천
    GET /api/policies/jobs/ai-recommend/

    GPT를 사용하여 사용자 프로필 기반 채용공고 추천
    """
    user = request.user
    user_region = user.region
    user_education = user.education
    user_interests = user.interests or []
    user_bio = user.bio or ""

    # 1. 규칙 기반 필터링으로 후보 채용공고 추출 (10개)
    base_queryset = Job.objects.all()

    # 지역 우선, 없으면 전국
    queryset = base_queryset.filter(address__contains=user_region)
    if queryset.count() < 5:
        queryset = base_queryset.all()

    candidate_jobs = list(queryset.order_by('-posted_date')[:10])

    # 후보가 너무 적으면 규칙 기반으로 폴백
    if len(candidate_jobs) < 3:
        return _fallback_to_rule_based_jobs(candidate_jobs, user)

    # 2. OpenAI API 호출
    try:
        openai_api_key = os.getenv('GMS_API_KEY')
        if not openai_api_key:
            return _fallback_to_rule_based_jobs(candidate_jobs, user)


        # 프롬프트 생성
        user_profile = f"""
사용자 정보:
- 거주지: {user_region}
- 학력: {user_education}
- 관심분야: {', '.join(user_interests) if user_interests else '없음'}
- 자기소개: {user_bio if user_bio else '없음'}
"""

        candidates_text = "\n".join([
            f"{i+1}. [ID: {job.id}] {job.company_name} - {job.job_title}\n   고용형태: {job.employment_type}, 급여: {job.salary}, 지역: {job.address}\n   경력: {job.required_career}, 학력: {job.required_education}"
            for i, job in enumerate(candidate_jobs)
        ])

        prompt = f"""당신은 취업 컨설턴트입니다. 다음 사용자 프로필을 분석하여 가장 적합한 채용공고 3개를 추천해주세요.

{user_profile}

후보 채용공고:
{candidates_text}

다음 형식으로 정확히 3개를 추천해주세요:
1. [채용공고 ID]: 추천 이유 (한 줄로 간단명료하게)
2. [채용공고 ID]: 추천 이유
3. [채용공고 ID]: 추천 이유

추천 이유는 사용자의 프로필과 채용공고가 어떻게 매칭되는지 구체적으로 설명해주세요."""

        headers = {
            'Authorization': f'Bearer {openai_api_key}',
            'Content-Type': 'application/json'
        }

        payload = {
            'model': 'gpt-5-nano',
            'messages': [
                {
                    'role': 'system',
                    'content': '당신은 취업 전문 컨설턴트입니다. 사용자에게 가장 적합한 채용공고를 추천합니다.'
                },
                {
                    'role': 'user',
                    'content': prompt
                }
            ],
        }

        response = requests.post(
            'https://gms.ssafy.io/gmsapi/api.openai.com/v1/chat/completions',
            headers=headers,
            json=payload,
            timeout=30
        )

        if response.status_code != 200:
            return _fallback_to_rule_based_jobs(candidate_jobs, user)

        ai_response = response.json()
        ai_content = ai_response['choices'][0]['message']['content']

        # AI 응답 파싱
        recommended_jobs = _parse_ai_job_recommendations(ai_content, candidate_jobs, user)

        return Response({
            'count': len(recommended_jobs),
            'results': recommended_jobs,
            'ai_powered': True
        })

    except Exception as e:
        # AI 실패 시 규칙 기반으로 폴백
        import traceback
        return _fallback_to_rule_based_jobs(candidate_jobs, user)


def _fallback_to_rule_based_jobs(jobs, user):
    """AI 실패 시 규칙 기반 추천으로 폴백"""
    results = []
    for job in jobs[:3]:
        job_data = JobListSerializer(job).data

        reasons = []
        if user.region in job.address:
            reasons.append(f"거주지역({user.region})과 가까움")

        if job.required_education and ('무관' in job.required_education or user.education in job.required_education):
            reasons.append("학력 조건 충족")

        if job.employment_type:
            reasons.append(f"{job.employment_type}")

        job_data['reason'] = ' / '.join(reasons) if reasons else "신규 채용공고"
        results.append(job_data)

    return Response({
        'count': len(results),
        'results': results,
        'ai_powered': False
    })


def _parse_ai_job_recommendations(ai_content, candidate_jobs, user):
    """AI 응답에서 채용공고 ID와 추천 이유 추출"""
    import re

    recommended = []
    job_dict = {j.id: j for j in candidate_jobs}

    # "1. [123]: 이유" 또는 "1. 123: 이유" 형식 파싱
    lines = ai_content.strip().split('\n')
    for line in lines[:3]:
        # 채용공고 ID 추출
        match = re.search(r'\[?ID:\s*(\d+)\]?\s*:\s*(.+)', line)
        if not match:
            match = re.search(r'\[?(\d+)\]?\s*:\s*(.+)', line)

        if match:
            job_id = int(match.group(1))
            reason = match.group(2).strip()

            if job_id in job_dict:
                job = job_dict[job_id]
                job_data = JobListSerializer(job).data
                job_data['reason'] = reason
                recommended.append(job_data)

    # 파싱 실패 시 상위 3개 반환
    if not recommended:
        for job in candidate_jobs[:3]:
            job_data = JobListSerializer(job).data
            job_data['reason'] = "AI 추천 선정"
            recommended.append(job_data)

    return recommended


# 채용공고 북마크 관련 뷰
@api_view(['POST', 'DELETE'])
@permission_classes([IsAuthenticated])
def bookmark_job(request, job_id):
    """
    채용공고 북마크 추가/삭제
    POST /api/policies/jobs/{job_id}/bookmark/
    DELETE /api/policies/jobs/{job_id}/bookmark/
    """
    if request.method == 'POST':
        job = get_object_or_404(Job, id=job_id)

        # 이미 북마크 되어있는지 확인
        bookmark, created = JobBookmark.objects.get_or_create(
            user=request.user,
            job=job
        )

        if created:
            return Response({
                'message': '북마크되었습니다.'
            }, status=status.HTTP_201_CREATED)
        else:
            return Response({
                'message': '이미 북마크된 채용공고입니다.'
            }, status=status.HTTP_200_OK)

    elif request.method == 'DELETE':
        bookmark = get_object_or_404(
            JobBookmark,
            user=request.user,
            job_id=job_id
        )

        bookmark.delete()

        return Response({
            'message': '북마크가 취소되었습니다.'
        }, status=status.HTTP_204_NO_CONTENT)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def job_bookmark_list(request):
    """
    내 채용공고 북마크 목록
    GET /api/policies/job-bookmarks/
    """
    bookmarks = JobBookmark.objects.filter(user=request.user).select_related('job')
    serializer = JobBookmarkSerializer(bookmarks, many=True)
    return Response(serializer.data)
