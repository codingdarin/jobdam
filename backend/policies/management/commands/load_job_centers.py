"""
경기데이터드림 API에서 취업지원기관 데이터를 가져와 DB에 저장하는 Management Command

사용법:
    python manage.py load_job_centers
    python manage.py load_job_centers --limit 50
"""

import requests
import os
import time
from django.core.management.base import BaseCommand, CommandError
from policies.models import JobSupportCenter


class Command(BaseCommand):
    help = '경기데이터드림 API에서 취업지원기관 데이터를 가져와 DB에 저장합니다.'

    # Kakao Local API 설정
    KAKAO_API_KEY = os.environ.get('KAKAO_API_KEY', '')
    KAKAO_LOCAL_URL = 'https://dapi.kakao.com/v2/local/search/address.json'

    def add_arguments(self, parser):
        """명령어 옵션 추가"""
        parser.add_argument(
            '--limit',
            type=int,
            default=1000,
            help='로드할 최대 데이터 개수 (기본값: 1000)',
        )

    def handle(self, *args, **options):
        """명령어 실행"""
        limit = options['limit']

        self.stdout.write(self.style.SUCCESS('=' * 60))
        self.stdout.write(self.style.SUCCESS('취업지원기관 데이터 로드 시작'))
        self.stdout.write(self.style.SUCCESS('=' * 60))

        try:
            center_count = self.load_job_centers(limit)
            self.stdout.write(
                self.style.SUCCESS(f'\n✓ 취업지원기관 {center_count}개 로드 완료')
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'\n✗ 취업지원기관 로드 실패: {str(e)}')
            )
            import traceback
            self.stdout.write(self.style.ERROR(traceback.format_exc()))

        self.stdout.write(self.style.SUCCESS('\n' + '=' * 60))
        self.stdout.write(self.style.SUCCESS('데이터 로드 완료!'))
        self.stdout.write(self.style.SUCCESS('=' * 60))

    def get_coordinates_from_address(self, address):
        """
        Kakao Local API를 사용하여 주소 → 좌표 변환

        Args:
            address: 주소 문자열

        Returns:
            (latitude, longitude) 튜플 또는 (None, None)
        """
        if not self.KAKAO_API_KEY:
            self.stdout.write(self.style.WARNING(
                f'  ⚠️  KAKAO_API_KEY가 없어 좌표 변환 불가: {address}'
            ))
            return None, None

        try:
            headers = {'Authorization': f'KakaoAK {self.KAKAO_API_KEY}'}
            params = {'query': address}

            response = requests.get(
                self.KAKAO_LOCAL_URL,
                headers=headers,
                params=params,
                timeout=5
            )

            if response.status_code == 200:
                data = response.json()
                documents = data.get('documents', [])

                if documents:
                    # 첫 번째 결과 사용
                    location = documents[0]
                    lat = location.get('y')  # 위도
                    lng = location.get('x')  # 경도

                    if lat and lng:
                        return float(lat), float(lng)

            return None, None

        except Exception as e:
            self.stdout.write(self.style.WARNING(
                f'  ⚠️  좌표 변환 실패 ({address}): {str(e)}'
            ))
            return None, None

    def load_job_centers(self, limit=1000):
            api_key = os.environ.get('GYEONGGI_API_KEY', '')
            if not api_key:
                raise CommandError('환경변수 GYEONGGI_API_KEY가 설정되지 않았습니다.')

            url = 'https://openapi.gg.go.kr/GGEMPLTSP'
            centers_to_create = []
            page = 1
            total_loaded = 0

            while total_loaded < limit:
                params = {
                    'KEY': api_key,
                    'Type': 'json',
                    'pIndex': page,
                    'pSize': min(100, limit - total_loaded),
                }

                try:
                    self.stdout.write(f'페이지 {page} 요청 중...')
                    response = requests.get(url, params=params, timeout=30)
                    response.raise_for_status()
                    data = response.json()

                    # [중요] API 에러 응답 처리 (인증키 오류 등)
                    if 'RESULT' in data:
                        code = data['RESULT'].get('CODE')
                        msg = data['RESULT'].get('MESSAGE')
                        self.stdout.write(self.style.ERROR(f'  ❌ API 에러: {code} - {msg}'))
                        break

                    # [중요] 데이터 추출 로직 개선
                    res_root = data.get('GGEMPLTSP', [])
                    
                    # 데이터가 없는 경우 (보통 head만 오거나 아예 안 옴)
                    if not res_root or len(res_root) < 2:
                        # head 안의 결과 메시지 확인 (데이터 없음 등)
                        if res_root and 'head' in res_root[0]:
                            result = res_root[0]['head'][1].get('RESULT', {})
                            if result.get('CODE') == 'INFO-200': # 데이터 없음
                                self.stdout.write('모든 데이터를 읽었습니다.')
                            else:
                                self.stdout.write(f"알 수 없는 상태: {result.get('MESSAGE')}")
                        break
                    
                    items = res_root[1].get('row', [])
                    if not items:
                        break

                    self.stdout.write(f'→ {len(items)}개 항목 수신 (누적: {total_loaded})')

                    for item in items:
                        name = item.get('INST_NM', '')
                        # 도로명 -> 지번 순서로 주소 확인
                        address = item.get('REFINE_ROADNM_ADDR') or item.get('REFINE_LOTNO_ADDR') or ''
                        
                        if not name or not address:
                            continue

                        # 좌표 추출 (문자열일 수 있으므로 변환 처리)
                        lat_raw = item.get('REFINE_WGS84_LAT')
                        lng_raw = item.get('REFINE_WGS84_LOGT')
                        
                        lat, lng = None, None
                        if lat_raw and lng_raw:
                            try:
                                lat, lng = float(lat_raw), float(lng_raw)
                            except ValueError:
                                pass

                        # API 좌표가 없으면 Kakao 사용
                        if lat is None or lng is None:
                            lat, lng = self.get_coordinates_from_address(address)

                        if lat is None or lng is None:
                            continue

                        center = JobSupportCenter(
                            name=name[:200],
                            address=address[:300],
                            latitude=lat,
                            longitude=lng,
                            phone=item.get('CONTCT_NM', '')[:20] if item.get('CONTCT_NM') else '',
                            description=f"[{item.get('REGION_NM', '')}] {item.get('HMPG_NM', '')}"[:500],
                            external_id=f"GG_{item.get('INST_NM')}_{item.get('REFINE_ZIPNO', '00000')}",
                        )
                        centers_to_create.append(center)
                        total_loaded += 1

                        if total_loaded >= limit:
                            break

                    page += 1
                    # API 과부하 방지를 위한 미세 지연
                    time.sleep(0.1)

                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'처리 중 오류 발생: {str(e)}'))
                    break

            # bulk_create 저장
            if centers_to_create:
                self.stdout.write(f'DB 저장 중... ({len(centers_to_create)}개)')
                created = JobSupportCenter.objects.bulk_create(
                    centers_to_create,
                    ignore_conflicts=True
                )
                return len(created)
            
            return 0