"""
Celery 설정 파일
Windows 환경에서 자동화된 작업 스케줄링
"""
import os
from celery import Celery
from celery.schedules import crontab

# Django 설정 모듈 지정
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# Celery 앱 생성
app = Celery('config')

# Django settings.py에서 CELERY_ 로 시작하는 설정 로드
app.config_from_object('django.conf:settings', namespace='CELERY')

# Django 앱들에서 tasks.py 자동 발견
app.autodiscover_tasks()

# Beat 스케줄 설정
app.conf.beat_schedule = {
    # 매일 새벽 3시에 정책 데이터 동기화
    'sync-policies-daily': {
        'task': 'policies.tasks.sync_policies_task',
        'schedule': crontab(hour=3, minute=0),  # 매일 새벽 3시
    },
    # 테스트용: 5분마다 실행 (개발 중에만 사용)
    # 'sync-policies-test': {
    #     'task': 'policies.tasks.sync_policies_task',
    #     'schedule': 300.0,  # 5분 (초 단위)
    # },
}

@app.task(bind=True, ignore_result=True)
def debug_task(self):
    """디버그용 테스트 태스크"""
    pass
