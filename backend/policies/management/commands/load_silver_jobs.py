"""
한국노인인력개발원 자립형일자리 사업모집공고 API에서 노인 일자리 데이터 로드

사용법:
    python manage.py load_silver_jobs
    python manage.py load_silver_jobs --limit 100
"""

from django.core.management.base import BaseCommand
from policies.models import Job
import requests
import xml.etree.ElementTree as ET
import os
from datetime import datetime
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

class Command(BaseCommand):
    help = '한국노인인력개발원 API에서 노인 일자리 데이터를 로드합니다'

    def add_arguments(self, parser):
        parser.add_argument(
            '--limit',
            type=int,
            default=1000,
            help='로드할 최대 일자리 공고 개수 (기본: 1000)'
        )

    def get_text(self, element, tag_name, default=''):
        """XML 요소에서 텍스트 추출"""
        found = element.find(tag_name)
        if found is not None and found.text:
            return found.text.strip()
        return default

    def parse_date(self, date_str):
        """날짜 문자열을 datetime 객체로 변환 (YYYYMMDD)"""
        if not date_str or len(date_str) != 8:
            return None
        try:
            return datetime.strptime(date_str, '%Y%m%d').date()
        except ValueError:
            return None

    def handle(self, *args, **options):
        limit = options['limit']
        api_key = os.environ.get('SILVER_API_KEY')

        if not api_key:
            self.stdout.write(self.style.ERROR('[ERROR] SILVER_API_KEY 환경변수가 설정되지 않았습니다.'))
            return

        self.stdout.write(self.style.SUCCESS('=' * 70))
        self.stdout.write(self.style.SUCCESS('노인 일자리 데이터 로드 시작'))
        self.stdout.write(self.style.SUCCESS('=' * 70))

        created_count = 0
        updated_count = 0
        skipped_count = 0
        page_no = 1
        rows_per_page = 1000  # 한번에 가져올 개수

        try:
            while created_count + updated_count < limit:
                # API 요청
                url = 'http://apis.data.go.kr/B552474/JobBsnInfoService/getJobBsnRecruitList'
                params = {
                    'serviceKey': api_key,
                    'pageNo': page_no,
                    'numOfRows': rows_per_page
                }

                self.stdout.write(f'페이지 {page_no} 요청 중...')
                response = requests.get(url, params=params, timeout=30)

                if response.status_code != 200:
                    self.stdout.write(self.style.ERROR(f'[ERROR] API 요청 실패: {response.status_code}'))
                    break

                # XML 파싱
                root = ET.fromstring(response.content)

                # 결과 코드 확인
                result_code = root.find('.//resultCode')
                if result_code is not None and result_code.text != '00':
                    result_msg = root.find('.//resultMsg')
                    self.stdout.write(self.style.ERROR(f'[ERROR] API 오류: {result_msg.text if result_msg is not None else "Unknown"}'))
                    break

                # 전체 개수 확인
                total_count_elem = root.find('.//totalCount')
                if total_count_elem is not None:
                    total_count = int(total_count_elem.text)
                    self.stdout.write(f'전체 노인 일자리 공고: {total_count}개')

                # items 파싱
                items = root.findall('.//item')

                if not items:
                    self.stdout.write('더 이상 데이터가 없습니다.')
                    break

                for item in items:
                    if created_count + updated_count >= limit:
                        break

                    try:
                        # 구인상태 확인 - "모집중"만 저장
                        recruit_status = self.get_text(item, 'trnStatNm')
                        if recruit_status != '모집중':
                            skipped_count += 1
                            continue

                        # 필수 데이터 추출
                        proj_no = self.get_text(item, 'projNo')
                        if not proj_no:
                            continue

                        org_name = self.get_text(item, 'orgName', '정보없음')
                        work_place = self.get_text(item, 'workPlace', '정보없음')
                        region1 = self.get_text(item, 'dstrCd1Nm', '')
                        region2 = self.get_text(item, 'dstrCd2Nm', '')
                        salary = self.get_text(item, 'intCnt', '수행기관문의')
                        job_type = self.get_text(item, 'jobType', '')
                        recruit_count = self.get_text(item, 'hpInvtCnt', '0')

                        # 날짜 파싱
                        start_date_str = self.get_text(item, 'hpNotiSdate')
                        end_date_str = self.get_text(item, 'hpNotiEdate')

                        posted_date = self.parse_date(start_date_str)
                        # 등록일은 현재 날짜로 설정 (API에 없음)
                        registered_date = datetime.now().date()

                        # 지역 조합
                        if region2:
                            region = f"{region1} {region2}"
                        elif region1:
                            region = region1
                        else:
                            region = "전국"

                        # 공고 제목 생성
                        job_title = f"{work_place} - 노인 일자리"
                        if job_type:
                            job_title += f" ({job_type})"

                        # Job 모델에 저장
                        job_data = {
                            'job_title': job_title[:200],
                            'company_name': work_place[:100],
                            'employment_type': job_type if job_type else '자립형일자리',
                            'entry_type': '경력무관',
                            'required_career': '경력무관',
                            'required_education': '학력무관',
                            'salary': salary[:100],
                            'salary_type': '협의',
                            'address': region[:200],
                            'contact': org_name[:100],
                            'recruitment_period': f"{start_date_str[:4]}-{start_date_str[4:6]}-{start_date_str[6:]} ~ {end_date_str[:4]}-{end_date_str[4:6]}-{end_date_str[6:]}" if start_date_str and end_date_str else '정보없음',
                            'registration_agency': org_name[:100],
                            'posted_date': posted_date,
                            'registered_date': registered_date,
                            'api_source': 'silver',
                        }

                        # external_id로 중복 확인 후 생성/업데이트
                        job, created = Job.objects.update_or_create(
                            external_id=proj_no,
                            api_source='silver',
                            defaults=job_data
                        )

                        if created:
                            created_count += 1
                        else:
                            updated_count += 1

                        if (created_count + updated_count) % 10 == 0:
                            self.stdout.write(
                                f'진행 중... 생성: {created_count}, 업데이트: {updated_count}, '
                                f'건너뜀(완료): {skipped_count}'
                            )

                    except Exception as e:
                        self.stdout.write(self.style.WARNING(f'WARNING: 항목 파싱 에러: {str(e)}'))
                        continue

                # 다음 페이지로
                page_no += 1

                # 마지막 페이지 확인
                if len(items) < rows_per_page:
                    self.stdout.write('마지막 페이지에 도달했습니다.')
                    break

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'[ERROR] 데이터 로드 중 오류 발생: {str(e)}'))
            import traceback
            self.stdout.write(self.style.ERROR(traceback.format_exc()))

        # 결과 출력
        self.stdout.write('\n' + '=' * 70)
        self.stdout.write(self.style.SUCCESS('노인 일자리 데이터 로드 완료'))
        self.stdout.write('=' * 70)
        self.stdout.write(f'[OK] 생성된 공고: {created_count}개')
        self.stdout.write(f'[UPDATE] 업데이트된 공고: {updated_count}개')
        self.stdout.write(f'[SKIP] 건너뛴 공고 (완료/종료): {skipped_count}개')
        self.stdout.write(f'[TOTAL] 총 처리: {created_count + updated_count + skipped_count}개')
        self.stdout.write('')
