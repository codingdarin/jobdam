"""
정책 데이터 파싱 공통 유틸리티

load_youth_policies.py와 services.py에서 공유하는 로직
"""
import requests
import time
from datetime import datetime
import os


class RegionMapper:
    """
    VWORLD API를 사용하여 법정동코드 → 지역명 매핑
    """

    # 시도 코드 목록
    PROVINCE_CODES = [
        '11', '26', '27', '28', '29', '30', '31', '36',
        '41', '42', '43', '44', '45', '46', '47', '48', '50', '51'
    ]

    def __init__(self, api_key=None, verbose=False):
        """
        Args:
            api_key: VWORLD API 키 (없으면 환경변수에서 가져옴)
            verbose: 상세 로그 출력 여부
        """
        self.api_key = api_key or os.environ.get('VWORLD_API_KEY', '')
        self.base_url = 'https://api.vworld.kr/ned/data/admSiList'
        self.region_cache = {}
        self.verbose = verbose

    def build_cache(self):
        """VWORLD API로 법정동코드 → 지역명 매핑 테이블 구축"""
        if not self.api_key:
            return

        total_regions = 0

        for province_code in self.PROVINCE_CODES:
            try:
                params = {
                    'key': self.api_key,
                    'admCode': province_code,
                    'format': 'json',
                    'numOfRows': 1000,
                    'domain': 'https://github.com/kinam-ssafy'
                }

                response = requests.get(self.base_url, params=params, timeout=10)

                if response.status_code == 200:
                    data = response.json()
                    regions = data.get('admVOList', {}).get('admVOList', [])

                    for region in regions:
                        adm_code = region.get('admCode')
                        adm_name = region.get('admCodeNm')

                        if adm_code and adm_name:
                            self.region_cache[adm_code] = adm_name
                            total_regions += 1

                time.sleep(0.2)  # API 호출 간격

            except Exception as e:
                pass

    def get_region_name(self, zip_codes):
        """
        법정동코드로 지역명 추출 (모든 코드의 시도명)

        Args:
            zip_codes: "43111,43112,43113" 형태의 문자열

        Returns:
            "충청북도,경기도,서울특별시" 같은 콤마로 구분된 모든 시도명
        """
        if not zip_codes or not self.region_cache:
            return ''

        # 모든 코드에서 시도명 추출
        region_names = set()  # 중복 제거를 위해 set 사용

        for code in zip_codes.split(','):
            code = code.strip()
            if code:
                region_name = self.region_cache.get(code, '')

                # "서울특별시 강남구" → "서울특별시" 추출
                if region_name:
                    parts = region_name.split()
                    if len(parts) >= 1:
                        region_names.add(parts[0])  # 시도명만 추가

        # 콤마로 구분하여 반환
        return ','.join(sorted(region_names)) if region_names else ''


def parse_date(date_str):
    """
    날짜 문자열을 DateField 형식으로 변환

    Args:
        date_str: YYYYMMDD 형식의 날짜 문자열

    Returns:
        datetime.date 객체 또는 None
    """
    if not date_str or date_str.strip() == '':
        return None
    try:
        # YYYYMMDD 형식
        date_str = date_str.strip()
        if len(date_str) == 8 and date_str.isdigit():
            return datetime.strptime(date_str, '%Y%m%d').date()
    except:
        pass
    return None


def extract_age_range(min_age_str, max_age_str):
    """
    최소/최대 나이 추출

    Args:
        min_age_str: 최소 나이 문자열
        max_age_str: 최대 나이 문자열

    Returns:
        (age_min, age_max) 튜플
    """
    age_min = None
    age_max = None

    try:
        min_val = int(min_age_str) if min_age_str and min_age_str != '0' else None
        max_val = int(max_age_str) if max_age_str and max_age_str != '0' else None

        # 0세는 제한 없음으로 간주
        age_min = min_val if min_val and min_val > 0 else None
        age_max = max_val if max_val and max_val > 0 and max_val < 100 else None
    except:
        pass

    return age_min, age_max


def extract_target_tags(item):
    """
    취약계층 태그 추출

    Args:
        item: API 응답 아이템 (dict)

    Returns:
        쉼표로 구분된 태그 문자열 (예: "neet,low_income")
    """
    tags = []

    # 정책명, 정책설명, 지원내용 등에서 키워드 추출
    search_text = f"{item.get('plcyNm', '')} {item.get('plcyExplnCn', '')} {item.get('addAplyQlfcCndCn', '')}".lower()

    if 'neet' in search_text or '니트' in search_text or '청년실업' in search_text:
        tags.append('neet')
    if '저소득' in search_text or '저소득층' in search_text or 'low_income' in search_text or '기초생활' in search_text:
        tags.append('low_income')
    if '장애' in search_text or 'disabled' in search_text:
        tags.append('disabled')
    if '경력단절' in search_text or 'career_break' in search_text or '경단녀' in search_text:
        tags.append('career_break')

    return ','.join(tags) if tags else ''


def parse_education(edu_str):
    """
    학력 문자열 파싱

    Args:
        edu_str: 학력 문자열

    Returns:
        학력 코드 ('none', 'high', 'college', 'university')
    """
    if not edu_str:
        return 'none'

    edu_str = edu_str.lower()
    if '무관' in edu_str or '학력무관' in edu_str:
        return 'none'
    elif '고졸' in edu_str:
        return 'high'
    elif '전문대' in edu_str:
        return 'college'
    elif '대졸' in edu_str or '대학교' in edu_str:
        return 'university'

    return 'none'


def parse_career(career_str):
    """
    경력 문자열 파싱

    Args:
        career_str: 경력 문자열

    Returns:
        경력 코드 ('none', 'new', 'experienced')
    """
    if not career_str:
        return 'none'

    career_str = career_str.lower()
    if '무관' in career_str or '경력무관' in career_str:
        return 'none'
    elif '신입' in career_str:
        return 'new'
    elif '경력' in career_str:
        return 'experienced'

    return 'none'


def parse_int(value):
    """
    정수 파싱 (안전한 변환)

    Args:
        value: 변환할 값

    Returns:
        정수 또는 None
    """
    try:
        return int(value) if value else None
    except (ValueError, TypeError):
        return None
