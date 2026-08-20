"""
외부 API에서 정책 데이터를 동기화하는 관리 커맨드

Usage:
    python manage.py sync_policies
"""
from django.core.management.base import BaseCommand
from policies.services import sync_policies_from_api


class Command(BaseCommand):
    help = '외부 API에서 정책 및 채용 정보를 동기화합니다'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--youth',
            action='store_true',
            help='온통청년 API만 동기화',
        )
        parser.add_argument(
            '--jobaba',
            action='store_true',
            help='잡아바 API만 동기화',
        )
    
    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS('=== 정책 API 동기화 시작 ===')
        )
        
        # 전체 동기화
        stats = sync_policies_from_api()
        
        # 결과 출력
        self.stdout.write('\n=== 동기화 결과 ===')
        self.stdout.write(
            f"온통청년 - 생성: {stats['youth_created']}, "
            f"업데이트: {stats['youth_updated']}"
        )
        self.stdout.write(
            f"잡아바 - 생성: {stats['jobaba_created']}, "
            f"업데이트: {stats['jobaba_updated']}"
        )
        
        if stats['errors']:
            self.stdout.write(
                self.style.WARNING(f"\n에러 {len(stats['errors'])}건:")
            )
            for error in stats['errors'][:5]:  # 최대 5개만 출력
                self.stdout.write(self.style.ERROR(f"  - {error}"))
        
        self.stdout.write(
            self.style.SUCCESS('\n=== 동기화 완료 ===')
        )