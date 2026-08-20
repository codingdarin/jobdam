# 외부 API 연동 서비스

import requests
import json
from datetime import datetime
from django.conf import settings
from .models import Policy
from .utils import (
    RegionMapper,
    parse_date,
    extract_age_range,
    extract_target_tags,
    parse_education,
    parse_career,
    parse_int
)


class YouthPolicyAPI:
    """
    온통청년 API 연동 서비스
    https://www.youthcenter.go.kr/opi/empList.do
    """

    def __init__(self):
        self.api_key = settings.YOUTH_POLICY_API_KEY
        self.base_url = settings.YOUTH_POLICY_API_URL
        # 지역 매핑 유틸리티 (자동화 시 한번만 초기화)
        self.region_mapper = None
    
    def initialize_region_mapper(self):
        """지역 매핑 초기화 (한번만 실행)"""
        if self.region_mapper is None:
            self.region_mapper = RegionMapper(verbose=False)
            self.region_mapper.build_cache()

    def fetch_policies(self, display=100, page_index=1):
        """
        정책 데이터 가져오기

        Args:
            display: 한 페이지 결과 수 (최대 100)
            page_index: 페이지 번호

        Returns:
            list: 정책 데이터 리스트
        """
        params = {
            'apiKeyNm': self.api_key,
            'pageSize': display,
            'pageNum': page_index,
            'rtnType': 'json',
        }

        try:
            response = requests.get(
                self.base_url,
                params=params,
                timeout=30
            )
            response.raise_for_status()

            data = response.json()

            # 응답 코드 확인
            if data.get('resultCode') != 200:
                return []

            # 실제 데이터 추출
            result = data.get('result', {})
            items = result.get('youthPolicyList', [])

            return items

        except requests.exceptions.Timeout:
            return []
        except requests.exceptions.RequestException as e:
            return []
        except json.JSONDecodeError:
            return []
    
    def parse_policy_data(self, raw_data):
        """
        API 응답 데이터를 Policy 모델 형식으로 변환
        (load_youth_policies.py와 동일한 로직 사용)

        Args:
            raw_data: API에서 받은 원시 데이터

        Returns:
            dict: Policy 모델에 맞는 데이터
        """
        # 날짜 파싱
        application_start = parse_date(raw_data.get('bizPrdBgngYmd', ''))
        application_end = parse_date(raw_data.get('bizPrdEndYmd', ''))

        # 나이 범위 추출
        age_min, age_max = extract_age_range(
            raw_data.get('sprtTrgtMinAge', ''),
            raw_data.get('sprtTrgtMaxAge', '')
        )

        # 카테고리 - 정책키워드명 그대로 사용 (한글)
        category = raw_data.get('plcyKywdNm', None)

        # 법정동코드로 지역명 추출
        zip_codes = raw_data.get('zipCd', '')
        region = self.region_mapper.get_region_name(zip_codes) if self.region_mapper else ''
        if not region:
            region = raw_data.get('sprvsnInstCdNm', '전국')[:50]

        # 취약계층 태그 추출
        target_tags = extract_target_tags(raw_data)

        return {
            'title': raw_data.get('plcyNm', '제목 없음')[:200],
            'content': raw_data.get('plcyExplnCn', ''),
            'organization': raw_data.get('sprvsnInstCdNm', '정보 없음')[:100],
            'policy_type': 'policy',
            'category': category,
            'region': region,
            'age_min': age_min,
            'age_max': age_max,
            'support_detail': raw_data.get('plcySprtCn', ''),
            'application_start': application_start,
            'application_end': application_end,
            'target_tags': target_tags,
            'source_url': (raw_data.get('refUrlAddr1', '') or raw_data.get('refUrlAddr2', ''))[:500],
            'api_source': 'youthcenter',
            'external_id': raw_data.get('plcyNo', '')[:100],
        }


class JobabaAPI:
    """
    잡아바 API 연동 서비스
    경기도 일자리 정보
    """
    
    def __init__(self):
        self.api_key = settings.JOBABA_API_KEY
        self.base_url = settings.JOBABA_API_URL
    
    def fetch_jobs(self, page_index=1, page_size=100):
        """
        채용 공고 가져오기
        """
        url = f"{self.base_url}/{self.api_key}/json/GGJOBABARECRUSTATSVC/{page_index}/{page_size}"
        
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            
            if 'GGJOBABARECRUSTATSVC' in data:
                return data['GGJOBABARECRUSTATSVC'][1]['row']
            
            return []
        
        except requests.exceptions.RequestException as e:
            return []
    
    def parse_job_data(self, raw_data):
        """
        잡아바 API 데이터 파싱
        """
        # 급여 정보
        salary = f"{raw_data.get('SAL_TP_NM', '')} {raw_data.get('SAL', '')}"

        # 날짜 파싱
        application_end = parse_date(raw_data.get('RECRU_END_DE', ''))

        return {
            'title': raw_data.get('CMPNY_NM', '') + ' - ' + raw_data.get('RECRU_TITLE', ''),
            'content': raw_data.get('WORK_CN', ''),
            'organization': raw_data.get('CMPNY_NM', ''),
            'policy_type': 'job',
            'category': None,  # 채용공고는 카테고리 없음
            'region': raw_data.get('WORK_PARAR_NM', '경기'),
            'education': parse_education(raw_data.get('ACDMCR_NM', '')),
            'career': parse_career(raw_data.get('CAREER_CND_NM', '')),
            'salary': salary.strip(),
            'recruitment_count': parse_int(raw_data.get('RECRU_NOPE', '')),
            'application_end': application_end,
            'source_url': raw_data.get('CMPNY_URL', ''),
            'api_source': 'gyeonggi',
            'external_id': raw_data.get('RECRU_PBLANC_NO', ''),
        }


def sync_policies_from_api():
    """
    외부 API에서 정책/채용 정보 동기화

    Returns:
        dict: 동기화 결과 통계
    """
    stats = {
        'youth_created': 0,
        'youth_updated': 0,
        'jobaba_created': 0,
        'jobaba_updated': 0,
        'errors': []
    }

    # 온통청년 API 동기화
    youth_api = YouthPolicyAPI()

    # 지역 매핑 초기화 (한번만 실행)
    try:
        youth_api.initialize_region_mapper()
    except Exception as e:
        stats['errors'].append(f"지역 매핑 초기화 실패: {str(e)}")

    youth_policies = youth_api.fetch_policies()
    
    for raw_data in youth_policies:
        try:
            policy_data = youth_api.parse_policy_data(raw_data)
            external_id = policy_data.get('external_id')
            
            if external_id:
                policy, created = Policy.objects.update_or_create(
                    external_id=external_id,
                    api_source='youthcenter',
                    defaults=policy_data
                )
                
                if created:
                    stats['youth_created'] += 1
                else:
                    stats['youth_updated'] += 1
        
        except Exception as e:
            stats['errors'].append(f"온통청년 파싱 에러: {str(e)}")
    
    # 잡아바 API 동기화 (임시 비활성화 - 사용 여부 및 API 엔드포인트 확인 필요)
    # TODO: 필요할 경우 경기도 공공데이터 포털에서 정확한 서비스명과 API 형식 확인 후 활성화
    # jobaba_api = JobabaAPI()
    # jobs = jobaba_api.fetch_jobs()
    #
    # for raw_data in jobs:
    #     try:
    #         job_data = jobaba_api.parse_job_data(raw_data)
    #         external_id = job_data.get('external_id')
    #
    #         if external_id:
    #             policy, created = Policy.objects.update_or_create(
    #                 external_id=external_id,
    #                 api_source='gyeonggi',
    #                 defaults=job_data
    #             )
    #
    #             if created:
    #                 stats['jobaba_created'] += 1
    #             else:
    #                 stats['jobaba_updated'] += 1
    #
    #     except Exception as e:
    #         stats['errors'].append(f"잡아바 파싱 에러: {str(e)}")

    return stats