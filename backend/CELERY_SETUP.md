# 🚀 Celery Beat 자동화 설정 가이드 (Windows)

정책 데이터를 주기적으로 자동 동기화하는 Celery Beat 설정 방법입니다.

## 📋 목차
1. [필수 프로그램 설치](#1-필수-프로그램-설치)
2. [Python 패키지 설치](#2-python-패키지-설치)
3. [DB 마이그레이션](#3-db-마이그레이션)
4. [실행 방법](#4-실행-방법)
5. [테스트](#5-테스트)
6. [문제 해결](#6-문제-해결)

---

## 1. 필수 프로그램 설치

### Redis 설치 (메시지 브로커)

**방법 A: Memurai (Windows 전용, 권장)**
1. https://www.memurai.com/ 다운로드
2. 설치 후 자동 실행됨
3. Windows 서비스로 등록되어 재부팅 후에도 자동 실행

**방법 B: Docker 사용**
```bash
docker run -d -p 6379:6379 redis:alpine
```

**방법 C: WSL2 사용**
```bash
wsl
sudo apt-get update
sudo apt-get install redis-server
redis-server
```

---

## 2. Python 패키지 설치

```bash
cd backend
pip install -r requirements.txt
```

설치되는 패키지:
- `celery==5.4.0` - 비동기 작업 큐
- `redis==5.2.1` - Redis 클라이언트
- `django-celery-beat==2.7.0` - Django Admin에서 스케줄 관리
- `eventlet==0.37.0` - Windows에서 Celery 실행

---

## 3. DB 마이그레이션

Celery Beat의 스케줄 정보를 DB에 저장하기 위해 마이그레이션 필요:

```bash
python manage.py migrate
```

---

## 4. 실행 방법

### 터미널 3개를 열어서 각각 실행:

#### 터미널 1: Django 서버
```bash
cd backend
python manage.py runserver
```

#### 터미널 2: Celery Worker (작업 실행)
```bash
cd backend
celery -A config worker -l info -P eventlet
```

💡 **Windows 주의사항**: `-P eventlet` 옵션 필수!

#### 터미널 3: Celery Beat (스케줄러)
```bash
cd backend
celery -A config beat -l info --scheduler django_celery_beat.schedulers:DatabaseScheduler
```

---

## 5. 테스트

### 5.1 즉시 실행 테스트

Django shell에서 직접 실행:

```bash
python manage.py shell
```

```python
# 정책 동기화 태스크 즉시 실행
from policies.tasks import sync_policies_task
result = sync_policies_task.delay()

# 결과 확인
print(result.get(timeout=60))
```

### 5.2 간단한 테스트 태스크

```python
from policies.tasks import test_task
result = test_task.delay()
print(result.get())
```

### 5.3 Django Admin에서 스케줄 확인

1. http://localhost:8000/admin 접속
2. **Periodic Tasks** 메뉴에서 스케줄 확인/수정 가능

---

## 6. 스케줄 설정

현재 설정된 스케줄 (`config/celery.py`):

```python
# 매일 새벽 3시에 정책 동기화
'sync-policies-daily': {
    'task': 'policies.tasks.sync_policies_task',
    'schedule': crontab(hour=3, minute=0),
},
```

### 스케줄 변경 예시:

```python
from celery.schedules import crontab

# 매 시간마다
crontab(minute=0)

# 매일 오전 9시
crontab(hour=9, minute=0)

# 매주 월요일 오전 10시
crontab(hour=10, minute=0, day_of_week=1)

# 5분마다 (테스트용)
300.0  # 초 단위
```

---

## 7. 문제 해결

### Redis 연결 실패
```
Error: [Errno 111] Connection refused
```

**해결:**
1. Redis가 실행 중인지 확인:
   ```bash
   redis-cli ping
   # 응답: PONG
   ```
2. Redis 재시작:
   - Memurai: Windows 서비스에서 재시작
   - Docker: `docker restart <container_id>`

### Celery Worker 실행 오류
```
Task handler raised error: ValueError('not enough values to unpack')
```

**해결:**
Windows에서는 반드시 eventlet 사용:
```bash
celery -A config worker -P eventlet
```

### 태스크가 실행되지 않음

**확인 사항:**
1. Worker가 실행 중인가?
2. Beat가 실행 중인가?
3. Redis가 실행 중인가?
4. DB에 스케줄이 등록되어 있는가? (Admin 확인)

---

## 8. 프로덕션 배포 시

### Windows 서비스로 등록 (NSSM 사용)

1. NSSM 다운로드: https://nssm.cc/download
2. Worker 서비스 등록:
```cmd
nssm install CeleryWorker
Path: C:\path\to\python.exe
Arguments: -m celery -A config worker -P eventlet
Startup directory: C:\path\to\backend
```

3. Beat 서비스 등록:
```cmd
nssm install CeleryBeat
Path: C:\path\to\python.exe
Arguments: -m celery -A config beat --scheduler django_celery_beat.schedulers:DatabaseScheduler
Startup directory: C:\path\to\backend
```

---

## 9. 유용한 명령어

```bash
# Celery Worker 상태 확인
celery -A config inspect active

# 대기 중인 태스크 확인
celery -A config inspect scheduled

# 등록된 태스크 목록 확인
celery -A config inspect registered

# 특정 태스크 취소
celery -A config control revoke <task_id>

# 모든 Worker 재시작
celery -A config control shutdown
```

---

## 10. 로그 확인

Celery 로그는 터미널에 실시간으로 출력됩니다.

파일로 저장하려면:
```bash
celery -A config worker -P eventlet -l info --logfile=celery_worker.log
celery -A config beat -l info --logfile=celery_beat.log
```

---

## 📚 참고 자료

- Celery 공식 문서: https://docs.celeryproject.org/
- django-celery-beat: https://django-celery-beat.readthedocs.io/
- Redis: https://redis.io/docs/
