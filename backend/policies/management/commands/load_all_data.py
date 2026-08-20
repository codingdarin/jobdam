"""
모든 초기 데이터를 한번에 로드하는 통합 커맨드

사용법:
    python manage.py load_all_data
    python manage.py load_all_data --skip-api  (API 로드 건너뛰기)
    python manage.py load_all_data --policy-limit 100  (정책 데이터 100개만)
    python manage.py load_all_data --job-center-limit 50  (취업지원센터 50개만)
    python manage.py load_all_data --clear  (기존 데이터 삭제 후 로드)
"""

from django.core.management.base import BaseCommand
from django.core.management import call_command
from django.db import transaction
import sys


class Command(BaseCommand):
    help = '모든 초기 데이터를 한번에 로드합니다 (fixtures + API 데이터)'

    def add_arguments(self, parser):
        """명령어 옵션 추가"""
        parser.add_argument(
            '--skip-api',
            action='store_true',
            help='API에서 정책 데이터 로드를 건너뜁니다 (fixtures만 로드)'
        )
        parser.add_argument(
            '--policy-limit',
            type=int,
            default=5000,
            help='로드할 정책 데이터 개수 (기본: 1000)'
        )
        parser.add_argument(
            '--job-center-limit',
            type=int,
            default=1000,
            help='로드할 취업지원센터 데이터 개수 (기본: 1000)'
        )
        parser.add_argument(
            '--pwd-job-limit',
            type=int,
            default=1000,
            help='로드할 장애인 채용공고 개수 (기본: 1000)'
        )
        parser.add_argument(
            '--silver-job-limit',
            type=int,
            default=1000,
            help='로드할 노인 일자리 공고 개수 (기본: 1000)'
        )
        parser.add_argument(
            '--clear',
            action='store_true',
            help='기존 데이터를 모두 삭제한 후 로드합니다 (주의: 모든 데이터 삭제)'
        )

    def clear_existing_data(self):
        """기존 데이터 삭제 (--clear 옵션)"""
        from accounts.models import User
        from community.models import Post, Comment
        from policies.models import Policy, JobSupportCenter

        self.stdout.write(self.style.WARNING('⚠️  기존 데이터 삭제 중...'))

        # 외래 키 순서 고려하여 삭제
        Comment.objects.all().delete()
        Post.objects.all().delete()
        Policy.objects.all().delete()
        JobSupportCenter.objects.all().delete()

        # User는 마지막에 삭제 (다른 테이블에서 참조할 수 있음)
        # superuser는 제외하고 삭제할 수도 있음
        User.objects.filter(is_superuser=False).delete()

        self.stdout.write(self.style.SUCCESS('✅ 기존 데이터 삭제 완료'))

    def validate_foreign_keys(self):
        """fixtures 로드 후 외래 키 유효성 검증"""
        from accounts.models import User
        from community.models import Post, Comment

        # User가 제대로 로드되었는지 확인
        user_count = User.objects.count()
        if user_count == 0:
            self.stdout.write(self.style.ERROR('⚠️  경고: User 데이터가 없습니다!'))
            return False

        self.stdout.write(self.style.SUCCESS(f'✓ User 데이터: {user_count}명'))

        # Post의 user 외래 키 검증
        invalid_posts = Post.objects.exclude(user__in=User.objects.all())
        if invalid_posts.exists():
            self.stdout.write(self.style.ERROR(f'⚠️  경고: 유효하지 않은 user를 참조하는 Post {invalid_posts.count()}개 발견'))
            for post in invalid_posts[:5]:  # 처음 5개만 출력
                self.stdout.write(self.style.ERROR(f'   - Post #{post.id}: user_id={post.user_id}'))
            return False

        # Comment의 user 외래 키 검증
        invalid_comments = Comment.objects.exclude(user__in=User.objects.all())
        if invalid_comments.exists():
            self.stdout.write(self.style.ERROR(f'⚠️  경고: 유효하지 않은 user를 참조하는 Comment {invalid_comments.count()}개 발견'))
            return False

        # Comment의 post 외래 키 검증
        invalid_comment_posts = Comment.objects.exclude(post__in=Post.objects.all())
        if invalid_comment_posts.exists():
            self.stdout.write(self.style.ERROR(f'⚠️  경고: 유효하지 않은 post를 참조하는 Comment {invalid_comment_posts.count()}개 발견'))
            for comment in invalid_comment_posts[:5]:  # 처음 5개만 출력
                self.stdout.write(self.style.ERROR(f'   - Comment #{comment.id}: post_id={comment.post_id}'))
            return False

        self.stdout.write(self.style.SUCCESS('✓ 외래 키 검증 완료'))
        return True

    def handle(self, *args, **options):
        """명령어 실행"""
        skip_api = options['skip_api']
        policy_limit = options['policy_limit']
        job_center_limit = options['job_center_limit']
        pwd_job_limit = options['pwd_job_limit']
        silver_job_limit = options['silver_job_limit']
        clear_data = options['clear']

        self.stdout.write(self.style.SUCCESS('=' * 70))
        self.stdout.write(self.style.SUCCESS('통합 데이터 로드 시작'))
        self.stdout.write(self.style.SUCCESS('=' * 70))

        # 0. 기존 데이터 삭제 (옵션)
        if clear_data:
            self.stdout.write('\n' + '─' * 70)
            self.stdout.write(self.style.WARNING('[0/5] 기존 데이터 삭제'))
            self.stdout.write('─' * 70)
            try:
                self.clear_existing_data()
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'❌ 데이터 삭제 실패: {str(e)}'))
                return

        # 1. Accounts Fixtures 로드
        self.stdout.write('\n' + '─' * 70)
        self.stdout.write(self.style.WARNING('[1/5] Accounts 초기 데이터 로드 중...'))
        self.stdout.write('─' * 70)
        try:
            call_command('loaddata', 'accounts/fixtures/accounts.json', verbosity=1)
            self.stdout.write(self.style.SUCCESS('✅ Accounts 데이터 로드 완료'))

            # User 데이터 확인
            from accounts.models import User
            user_count = User.objects.count()
            self.stdout.write(self.style.SUCCESS(f'   → User {user_count}명 로드됨'))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ Accounts 데이터 로드 실패: {str(e)}'))
            self.stdout.write(self.style.WARNING('   → accounts/fixtures/accounts.json 파일을 확인하세요'))
            self.stdout.write(self.style.WARNING('   → 이미 데이터가 있다면 --clear 옵션을 사용하세요'))
            import traceback
            self.stdout.write(self.style.ERROR(traceback.format_exc()))
            return  # Accounts 로드 실패 시 중단

        # 2. Community Fixtures 로드
        self.stdout.write('\n' + '─' * 70)
        self.stdout.write(self.style.WARNING('[2/5] Community 초기 데이터 로드 중...'))
        self.stdout.write('─' * 70)
        try:
            call_command('loaddata', 'community/fixtures/community.json', verbosity=1)
            self.stdout.write(self.style.SUCCESS('✅ Community 기본 데이터 로드 완료'))

            # 잡담 카테고리 추가 로드
            try:
                call_command('loaddata', 'community/fixtures/review_posts.json', verbosity=1)
                self.stdout.write(self.style.SUCCESS('✅ 잡담 카테고리 데이터 로드 완료'))
            except Exception as e:
                self.stdout.write(self.style.WARNING(f'⚠️  잡담 데이터 로드 실패 (선택사항): {str(e)}'))

            # 외래 키 검증
            if not self.validate_foreign_keys():
                self.stdout.write(self.style.ERROR('❌ 외래 키 검증 실패'))
                self.stdout.write(self.style.WARNING('   → fixtures 파일의 user_id를 확인하세요'))
                return

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ Community 데이터 로드 실패: {str(e)}'))
            self.stdout.write(self.style.WARNING('   → community/fixtures/community.json 파일을 확인하세요'))
            self.stdout.write(self.style.WARNING('   → Post/Comment의 user_id가 accounts.json에 있는지 확인하세요'))
            import traceback
            self.stdout.write(self.style.ERROR(traceback.format_exc()))
            return  # Community 로드 실패 시 API 로드는 계속

        # 3. 정책 데이터 로드 (API)
        if skip_api:
            self.stdout.write('\n' + '─' * 70)
            self.stdout.write(self.style.WARNING('[3/5] 정책 데이터 로드 건너뛰기 (--skip-api)'))
            self.stdout.write('─' * 70)
        else:
            self.stdout.write('\n' + '─' * 70)
            self.stdout.write(self.style.WARNING(f'[3/5] 정책 데이터 로드 중... (최대 {policy_limit}개)'))
            self.stdout.write('─' * 70)
            try:
                call_command('load_youth_policies', limit=policy_limit, verbosity=1)
                self.stdout.write(self.style.SUCCESS('정책 데이터 로드 완료'))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'정책 데이터 로드 실패: {str(e)}'))
                self.stdout.write(self.style.WARNING('   → YOUTH_API_KEY 환경변수를 확인하세요'))
                import traceback
                self.stdout.write(self.style.ERROR(traceback.format_exc()))

        # 4. 취업지원센터 데이터 로드 (API)
        if skip_api:
            self.stdout.write('\n' + '─' * 70)
            self.stdout.write(self.style.WARNING('[4/6] 취업지원센터 데이터 로드 건너뛰기 (--skip-api)'))
            self.stdout.write('─' * 70)
        else:
            self.stdout.write('\n' + '─' * 70)
            self.stdout.write(self.style.WARNING(f'[4/6] 취업지원센터 데이터 로드 중... (최대 {job_center_limit}개)'))
            self.stdout.write('─' * 70)
            try:
                call_command('load_job_centers', limit=job_center_limit, verbosity=1)
                self.stdout.write(self.style.SUCCESS('취업지원센터 데이터 로드 완료'))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'취업지원센터 데이터 로드 실패: {str(e)}'))
                self.stdout.write(self.style.WARNING('   → GYEONGGI_API_KEY 환경변수를 확인하세요'))
                import traceback
                self.stdout.write(self.style.ERROR(traceback.format_exc()))

        # 5. 장애인 채용공고 데이터 로드 (API)
        if skip_api:
            self.stdout.write('\n' + '─' * 70)
            self.stdout.write(self.style.WARNING('[5/7] 장애인 채용공고 데이터 로드 건너뛰기 (--skip-api)'))
            self.stdout.write('─' * 70)
        else:
            self.stdout.write('\n' + '─' * 70)
            self.stdout.write(self.style.WARNING(f'[5/7] 장애인 채용공고 데이터 로드 중... (최대 {pwd_job_limit}개)'))
            self.stdout.write('─' * 70)
            try:
                call_command('load_pwd_jobs', limit=pwd_job_limit, verbosity=1)
                self.stdout.write(self.style.SUCCESS('장애인 채용공고 데이터 로드 완료'))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'장애인 채용공고 데이터 로드 실패: {str(e)}'))
                self.stdout.write(self.style.WARNING('   → PWD_API_KEY 환경변수를 확인하세요'))
                import traceback
                self.stdout.write(self.style.ERROR(traceback.format_exc()))

        # 6. 노인 일자리 데이터 로드 (API)
        if skip_api:
            self.stdout.write('\n' + '─' * 70)
            self.stdout.write(self.style.WARNING('[6/7] 노인 일자리 데이터 로드 건너뛰기 (--skip-api)'))
            self.stdout.write('─' * 70)
        else:
            self.stdout.write('\n' + '─' * 70)
            self.stdout.write(self.style.WARNING(f'[6/7] 노인 일자리 데이터 로드 중... (최대 {silver_job_limit}개)'))
            self.stdout.write('─' * 70)
            try:
                call_command('load_silver_jobs', limit=silver_job_limit, verbosity=1)
                self.stdout.write(self.style.SUCCESS('노인 일자리 데이터 로드 완료'))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'노인 일자리 데이터 로드 실패: {str(e)}'))
                self.stdout.write(self.style.WARNING('   → SILVER_API_KEY 환경변수를 확인하세요'))
                import traceback
                self.stdout.write(self.style.ERROR(traceback.format_exc()))

        # 7. 완료 메시지
        self.stdout.write('\n' + '─' * 70)
        self.stdout.write(self.style.WARNING('[7/7] 데이터 로드 요약'))
        self.stdout.write('─' * 70)

        # 데이터베이스 통계 출력
        try:
            from accounts.models import User
            from community.models import Post, Comment
            from policies.models import Policy, JobSupportCenter, Job

            user_count = User.objects.count()
            post_count = Post.objects.count()
            comment_count = Comment.objects.count()
            policy_count = Policy.objects.count()
            job_center_count = JobSupportCenter.objects.count()
            job_count = Job.objects.count()

            self.stdout.write(f'  사용자: {user_count}명')
            self.stdout.write(f'  게시글: {post_count}개')
            self.stdout.write(f'  댓글: {comment_count}개')
            self.stdout.write(f'  정책: {policy_count}개')
            self.stdout.write(f'  취업지원센터: {job_center_count}개')
            self.stdout.write(f'  채용공고: {job_count}개')

        except Exception as e:
            self.stdout.write(self.style.WARNING(f'통계 조회 실패: {str(e)}'))

        self.stdout.write('\n' + '=' * 70)
        self.stdout.write(self.style.SUCCESS('모든 데이터 로드 완료!'))
        self.stdout.write(self.style.SUCCESS('=' * 70))
        self.stdout.write('')
        self.stdout.write(self.style.SUCCESS('사용 팁:'))
        self.stdout.write('  • 기존 데이터 삭제 후 로드: python manage.py load_all_data --clear')
        self.stdout.write('  • API 로드 건너뛰기: python manage.py load_all_data --skip-api')
        self.stdout.write('  • 정책 개수 제한: python manage.py load_all_data --policy-limit 100')
        self.stdout.write('  • 취업지원센터 개수 제한: python manage.py load_all_data --job-center-limit 50')
        self.stdout.write('  • 장애인 채용공고 개수 제한: python manage.py load_all_data --pwd-job-limit 100')
        self.stdout.write('  • 노인 일자리 개수 제한: python manage.py load_all_data --silver-job-limit 100')
        self.stdout.write('  • 조합 예시: python manage.py load_all_data --clear --skip-api')
        self.stdout.write('')
