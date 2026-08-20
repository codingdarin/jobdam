"""
온통청년 API에서 청년정책 데이터를 가져와 DB에 저장하는 Management Command
(VWORLD API 지역 매핑 추가 버전)

사용법:
    python manage.py load_youth_policies
    python manage.py load_youth_policies --limit 50
"""

import requests
import os
from django.core.management.base import BaseCommand, CommandError
from policies.models import Policy
from policies.utils import (
    RegionMapper,
    parse_date,
    extract_age_range,
    extract_target_tags
)


class Command(BaseCommand):
    help = '온통청년 API에서 청년정책 데이터를 가져와 DB에 저장합니다.'

    def __init__(self):
        super().__init__()
        # 지역 매핑 유틸리티
        self.region_mapper = None

    def add_arguments(self, parser):
        """명령어 옵션 추가"""
        parser.add_argument(
            '--limit',
            type=int,
            default=5000,
            help='로드할 최대 데이터 개수 (기본값: 100)',
        )

    def handle(self, *args, **options):
        """명령어 실행"""
        limit = options['limit']

        self.stdout.write(self.style.SUCCESS('=' * 60))
        self.stdout.write(self.style.SUCCESS('온통청년 API 데이터 로드 시작'))
        self.stdout.write(self.style.SUCCESS('=' * 60))

        # VWORLD API로 지역 매핑 테이블 구축
        self.region_mapper = RegionMapper(verbose=True)
        self.region_mapper.build_cache()

        try:
            policy_count = self.load_youth_policies(limit)
            self.stdout.write(
                self.style.SUCCESS(f'\n✓ 청년정책 {policy_count}개 로드 완료')
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'\n✗ 청년정책 로드 실패: {str(e)}')
            )
            import traceback
            self.stdout.write(self.style.ERROR(traceback.format_exc()))

        self.stdout.write(self.style.SUCCESS('\n' + '=' * 60))
        self.stdout.write(self.style.SUCCESS('API 데이터 로드 완료!'))
        self.stdout.write(self.style.SUCCESS('=' * 60))

    def map_category(self, plcy_kywd_nm, mclsf_nm):
        """
        정책키워드명을 그대로 사용 (API 실제 값 사용)

        온통청년 API plcyKywdNm 값:
        대출, 보조금, 바우처, 금리혜택, 교육지원, 맞춤형상담서비스,
        인턴, 벤처, 중소기업, 청년가장, 장기미취업청년, 공공임대주택,
        신용회복, 육아, 출산, 해외진출, 주거지원 등
        """
        # 정책키워드명 그대로 반환 (한글 카테고리)
        return plcy_kywd_nm if plcy_kywd_nm else None


    def load_youth_policies(self, limit=100):
        """
        온통청년 API에서 청년정책 데이터 가져오기
        
        API 문서: https://www.youthcenter.go.kr/opi/openApiIntro.do
        """
        api_key = os.environ.get('YOUTH_API_KEY', '')
        
        if not api_key:
            raise CommandError(
                '환경변수 YOUTH_API_KEY가 설정되지 않았습니다.\n'
                '.env 파일에 API 키를 추가해주세요.'
            )

        # 온통청년 API 엔드포인트 (기존 파일과 동일)
        url = 'https://www.youthcenter.go.kr/go/ythip/getPlcy'
        
        policies_to_create = []
        page = 1
        total_loaded = 0
        skipped = 0

        while total_loaded < limit:
            # API 파라미터 (기존 파일과 동일)
            params = {
                'apiKeyNm': api_key,
                'pageSize': min(100, limit - total_loaded),
                'pageNum': page,
                'rtnType': 'json',
                'srchPolyBizSecd': '003001',  # 일자리 분야만
            }

            try:
                self.stdout.write(f'페이지 {page} 요청 중...')
                response = requests.get(url, params=params, timeout=30)
                response.raise_for_status()
                
                # JSON 응답 파싱
                data = response.json()
                
                # 응답 코드 확인
                if data.get('resultCode') != 200:
                    self.stdout.write(
                        self.style.WARNING(f"API 오류: {data.get('resultMessage', '알 수 없는 오류')}")
                    )
                    break
                
                # 실제 데이터 추출
                result = data.get('result', {})
                items = result.get('youthPolicyList', [])
                
                if not items:
                    self.stdout.write('더 이상 데이터가 없습니다.')
                    break

                self.stdout.write(f'→ {len(items)}개 항목 수신')

                for item in items:
                    # 정책대분류명이 "일자리"인 것만 필터링
                    lclsf_nm = item.get('lclsfNm', '')
                    if lclsf_nm != '일자리':
                        continue

                    # 날짜 파싱
                    application_start = parse_date(item.get('bizPrdBgngYmd', ''))
                    application_end = parse_date(item.get('bizPrdEndYmd', ''))

                    # 나이 범위 추출
                    age_min, age_max = extract_age_range(
                        item.get('sprtTrgtMinAge', ''),
                        item.get('sprtTrgtMaxAge', '')
                    )

                    # 카테고리 매핑
                    category = self.map_category(
                        item.get('plcyKywdNm', ''),
                        item.get('mclsfNm', '')
                    )

                    # 법정동코드로 지역명 추출
                    zip_codes = item.get('zipCd', '')
                    region = self.region_mapper.get_region_name(zip_codes) if self.region_mapper else ''
                    if not region:
                        region = item.get('sprvsnInstCdNm', '')[:50] or '전국'

                    # source_url 체크 - 없으면 건너뛰기
                    source_url = item.get('refUrlAddr1', '')[:500] or item.get('refUrlAddr2', '')[:500]
                    if not source_url:
                        skipped += 1
                        continue

                    # Policy 객체 생성
                    policy = Policy(
                        # 기본 정보
                        title=item.get('plcyNm', '')[:200],
                        content=item.get('plcyExplnCn', ''),
                        organization=item.get('sprvsnInstCdNm', '')[:100],
                        policy_type='policy',
                        category=category,

                        # 🆕 조건 (지역 정보 추가)
                        region=region,
                        age_min=age_min,
                        age_max=age_max,
                        education=None,
                        career=None,
                        salary=None,

                        # 상세 정보
                        support_detail=item.get('plcySprtCn', ''),
                        recruitment_count=None,

                        # 기간
                        application_start=application_start,
                        application_end=application_end,

                        # 추가
                        target_tags=extract_target_tags(item),
                        source_url=source_url,
                        api_source='youthcenter',
                        external_id=item.get('plcyNo', '')[:100],
                        view_count=0,
                    )
                    policies_to_create.append(policy)
                    total_loaded += 1
                    
                    if total_loaded >= limit:
                        break

                # 다음 페이지로
                page += 1

            except requests.RequestException as e:
                self.stdout.write(
                    self.style.WARNING(f'API 요청 오류 (페이지 {page}): {str(e)}')
                )
                break
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'데이터 처리 오류: {str(e)}')
                )
                import traceback
                self.stdout.write(traceback.format_exc())
                break

        # bulk_create로 한번에 저장 (성능 최적화)
        if policies_to_create:
            self.stdout.write(f'\n데이터베이스에 저장 중...')
            created_policies = Policy.objects.bulk_create(
                policies_to_create,
                ignore_conflicts=True  # 중복 시 무시 (external_id 기준)
            )
            self.stdout.write(f'✓ {len(created_policies)}개 저장 완료')
            if skipped > 0:
                self.stdout.write(self.style.WARNING(f'⚠ {skipped}개 건너뜀 (신청 링크 없음)'))

        return len(policies_to_create)