"""
한국장애인고용공단 장애인 구인 실시간 현황 API에서 채용공고 데이터 로드

사용법:
    python manage.py load_pwd_jobs
    python manage.py load_pwd_jobs --limit 100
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
    help = '한국장애인고용공단 API에서 장애인 채용공고 데이터를 로드합니다'

    def add_arguments(self, parser):
        parser.add_argument(
            '--limit',
            type=int,
            default=1000,
            help='로드할 최대 채용공고 개수 (기본: 1000)'
        )

    def handle(self, *args, **options):
        limit = options['limit']
        api_key = os.environ.get('PWD_API_KEY')

        if not api_key:
            self.stdout.write(self.style.ERROR('❌ PWD_API_KEY 환경변수가 설정되지 않았습니다.'))
            return

        self.stdout.write(self.style.SUCCESS('=' * 70))
        self.stdout.write(self.style.SUCCESS('장애인 채용공고 데이터 로드 시작'))
        self.stdout.write(self.style.SUCCESS('=' * 70))

        created_count = 0
        updated_count = 0
        page_no = 1
        rows_per_page = 100  # 한번에 가져올 개수

        try:
            while created_count + updated_count < limit:
                # API 요청
                url = 'https://apis.data.go.kr/B552583/job/job_list'
                params = {
                    'serviceKey': api_key,
                    'pageNo': page_no,
                    'numOfRows': rows_per_page
                }

                self.stdout.write(f'페이지 {page_no} 요청 중...')
                response = requests.get(url, params=params, timeout=30)

                if response.status_code != 200:
                    self.stdout.write(self.style.ERROR(f'❌ API 요청 실패: {response.status_code}'))
                    break

                # XML 파싱
                root = ET.fromstring(response.content)

                # 결과 코드 확인
                result_code = root.find('.//resultCode')
                if result_code is not None and result_code.text != '0000':
                    result_msg = root.find('.//resultMsg')
                    self.stdout.write(self.style.ERROR(f'❌ API 오류: {result_msg.text if result_msg is not None else "Unknown"}'))
                    break

                # 전체 개수 확인
                total_count_elem = root.find('.//totalCount')
                if total_count_elem is not None:
                    total_count = int(total_count_elem.text)
                    self.stdout.write(f'전체 채용공고: {total_count}개')

                # items 파싱
                items = root.findall('.//item')

                if not items:
                    self.stdout.write('더 이상 데이터가 없습니다.')
                    break

                for item in items:
                    if created_count + updated_count >= limit:
                        break

                    try:
                        # 날짜 파싱
                        posted_date_str = self.get_text(item, 'offerregDt')
                        registered_date_str = self.get_text(item, 'regDt')

                        posted_date = self.parse_date(posted_date_str)
                        registered_date = self.parse_date(registered_date_str)

                        if not posted_date or not registered_date:
                            continue

                        # external_id 생성 (회사명 + 직종 + 등록일)
                        company_name = self.get_text(item, 'busplaName')
                        job_title = self.get_text(item, 'jobNm')
                        external_id = f"{company_name}_{job_title}_{registered_date_str}"

                        # 데이터 준비
                        job_data = {
                            'company_name': company_name,
                            'job_title': job_title,
                            'employment_type': self.get_text(item, 'empType'),
                            'entry_type': self.get_text(item, 'enterType'),
                            'required_career': self.get_text(item, 'reqCareer'),
                            'required_education': self.get_text(item, 'reqEduc'),
                            'salary': self.get_text(item, 'salary'),
                            'salary_type': self.get_text(item, 'salaryType'),
                            'contact': self.get_text(item, 'cntctNo'),
                            'address': self.get_text(item, 'compAddr'),
                            'recruitment_period': self.get_text(item, 'termDate'),
                            'registration_agency': self.get_text(item, 'regagnName'),
                            'posted_date': posted_date,
                            'registered_date': registered_date,
                            'external_id': external_id,
                        }

                        # 저장 또는 업데이트
                        job, created = Job.objects.update_or_create(
                            external_id=external_id,
                            defaults=job_data
                        )

                        if created:
                            created_count += 1
                        else:
                            updated_count += 1

                    except Exception as e:
                        self.stdout.write(self.style.WARNING(f'⚠️  항목 처리 실패: {str(e)}'))
                        continue

                self.stdout.write(f'페이지 {page_no} 완료: 생성 {created_count}, 업데이트 {updated_count}')

                # 다음 페이지로
                page_no += 1

                # 모든 데이터를 가져왔으면 종료
                if len(items) < rows_per_page:
                    break

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ 오류 발생: {str(e)}'))
            import traceback
            self.stdout.write(self.style.ERROR(traceback.format_exc()))

        # 결과 출력
        self.stdout.write('\n' + '=' * 70)
        self.stdout.write(self.style.SUCCESS('채용공고 데이터 로드 완료!'))
        self.stdout.write(self.style.SUCCESS('=' * 70))
        self.stdout.write(f'  생성: {created_count}개')
        self.stdout.write(f'  업데이트: {updated_count}개')
        self.stdout.write(f'  총 데이터: {Job.objects.count()}개')
        self.stdout.write('')

    def get_text(self, element, tag_name, default=''):
        """XML 요소에서 텍스트 추출"""
        elem = element.find(tag_name)
        return elem.text.strip() if elem is not None and elem.text else default

    def parse_date(self, date_str):
        """날짜 문자열을 date 객체로 변환 (YYYYMMDD 형식)"""
        if not date_str or len(date_str) != 8:
            return None
        try:
            return datetime.strptime(date_str, '%Y%m%d').date()
        except ValueError:
            return None
