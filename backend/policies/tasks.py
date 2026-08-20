"""
Celery 비동기 작업 태스크
주기적으로 실행되는 작업들을 정의합니다.
"""
from celery import shared_task
from django.core.mail import mail_admins
from .services import sync_policies_from_api


@shared_task(
    bind=True,
    name='policies.tasks.sync_policies_task',
    max_retries=3,
    default_retry_delay=60
)
def sync_policies_task(self):
    """
    정책 데이터 자동 동기화 태스크

    매일 새벽 3시에 실행됩니다.
    온통청년 API와 잡아바 API에서 최신 데이터를 가져와 DB에 저장합니다.

    Returns:
        dict: 동기화 결과 통계
    """
    try:
        # 정책 데이터 동기화 실행
        stats = sync_policies_from_api()

        return {
            'status': 'success',
            'stats': stats,
            'task_id': self.request.id
        }

    except Exception as exc:
        # 에러 발생 시 재시도
        # 최대 재시도 횟수에 도달하지 않았으면 재시도
        if self.request.retries < self.max_retries:
            raise self.retry(exc=exc)

        # 최종 실패 시 관리자에게 이메일 발송 (선택사항)
        # mail_admins(
        #     '정책 동기화 실패',
        #     f'정책 동기화 작업이 실패했습니다.\n\n{str(exc)}',
        #     fail_silently=True
        # )

        return {
            'status': 'failed',
            'error': str(exc),
            'task_id': self.request.id
        }


@shared_task(name='policies.tasks.cleanup_old_policies')
def cleanup_old_policies():
    """
    오래된 정책 데이터 정리 (선택사항)

    마감일이 지난 정책 중 일정 기간이 지난 데이터를 정리합니다.
    """
    from datetime import datetime, timedelta
    from .models import Policy

    # 마감일이 6개월 이전인 정책 삭제
    cutoff_date = datetime.now().date() - timedelta(days=180)

    deleted_count = Policy.objects.filter(
        application_end__lt=cutoff_date
    ).delete()[0]

    return {
        'status': 'success',
        'deleted_count': deleted_count
    }


@shared_task(name='policies.tasks.test_task')
def test_task():
    """
    Celery 동작 테스트용 간단한 태스크
    """
    return {'status': 'success', 'message': 'Celery가 정상 작동합니다!'}
