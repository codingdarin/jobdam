# 프로젝트 개선 투두리스트 (12.24)

## 🔍 1. 필터 & 리스트 (데이터 조회 및 로직 개선)

- ✅ **정렬 API**: 백엔드 ordering 파라미터 지원 완료 (-application_start, -view_count, application_end)
    - 기존 created_at → application_start로 통일
    - 정책: 최신순(시작일), 인기순, 마감 임박순
    - 커뮤니티: 최신순, 오래된순, 인기순, 댓글 많은순
    - NULL 값 처리 로직 추가 (start_null, app_null annotate)
- ✅ **지역 필터 우선순위 조정**: 지역 필터 적용 시 '선택 지역' 정책을 상단에 배치하고, 그 뒤에 '전국' 정책 카드가 이어지도록 정렬 로직 수정
    - 우선순위: 단일 지역(0) → 다중 지역(1) → 전국(2)
    - priority annotate 추가 및 정렬 로직 구현
- ✅ **뒤로가기 필터 상태 유지**: 정책 리스트 + 커뮤니티 리스트 모두 상태 관리 적용
    - URL 쿼리 기반 필터 상태 관리
    - 스크롤 위치 복원 기능
- ✅ **정렬 UI 추가**: 정렬 드롭다운 UI 추가 및 API 연동 완료
- ✅ **정책 카드 배지 개선**: NEW + 마감임박 배지를 카드 하단으로 이동, 좌측 정렬
    - NEW 배지 로직: created_at → application_start 기준 3일 이내
    - 마감임박과 통일성 확보 (둘 다 정책 일정 기준)
- **보기 방식 추가**: 전단지로 보기(카드뷰), 목록 보기 (리스트뷰)
- **상태 필터 추가**: 전체, 신청 예정, 신청 가능, 마감 상태별 필터링 기능 (DB 데이터 상태 보고 개선 방식 고민해서 적용 - null값이 많음)
- **추천 브랜치명**: `feature/list-filter`

## 🧱 2. 담벼락 & 카드 (메인 컨셉 및 UI)

- **에셋 적용**: 담벼락 배경 및 정책 카드 배경 이미지 에셋 적용
- **디자인 디테일**: 카드 상단 압정 에셋 삽입 및 호버(Hover) 효과 분리
- **페이지 이동 방식**: 부트스트랩 Carousel(옆 화살표)을 이용한 가로 페이지네이션 구현
- **혼합 섹션 추가**: 메인 화면 내 정책과 게시글이 섞인 카드 섹션 배치
- **추천 브랜치명**: `feature/wall-ui`

## 🔖 3. 후기 상호작용 (사용자 액션 기능)

- ✅ **도움이 돼요 로직**: 후기 '도움이 돼요' 클릭 시 DB 반영 및 새로고침 시에도 초기화되지 않도록 처리 완료
    - ReviewLike 모델 추가 (M2M 관계)
    - `/api/policies/reviews/{review_id}/like/` API 구현 (토글 방식)
    - annotate + Count로 쿼리 최적화
    - `like_count`, `is_liked` 필드 응답에 포함
- **프론트엔드 구현**: '도움이 돼요' 버튼 UI 및 카운팅 숫자 표시
- **신규 표시**: 24시간 이내 작성된 정책/게시글에 'New' 아이콘 노출 적용
- **추천 브랜치명**: `feature/interaction`

## 👤 4. 마이페이지 & 프로필 (개인화 기능)

- ✅ **프로필 API**: 백엔드 프로필 조회/수정 API 완료 (`/api/accounts/profile/`)
- ✅ **프로필 수정 페이지 신규 제작**: ProfileEditView.vue 구현 완료
    - 출생년도, 지역, 학력, 해당사항, 관심분야 수정 가능
    - 프로필 수정 시 경험치 +5 지급
    - 라우터 등록: `/mypage/edit`
    - MyPageView에서 버튼 연결 완료
- **뱃지 시스템 활성화**: 마이페이지 내 뱃지 획득 조건 확인 및 노출 로직 연결
- **추천 브랜치명**: `feature/profile-mypage`

## 📱 5. 공통 UI & 시스템 최적화

- **네비게이션 드롭다운 구조 개편**:
    - **취업 지원 정보**: 지원 정책 찾기, 지원 기관 찾기
    - **추천 정책**: 프로필 기반 추천, [beta] AI 기반 추천
    - **커뮤니티**: 정보 공유, 질문, 성공 인증, 잡담
    - **마이페이지**: 드롭다운메뉴 없음, 단일. (혹은 다른 아이디어?)
- **모바일 네비게이션**: 햄버거 메뉴 클릭 후 이동이나 페이지 다른 곳 클릭 시 자동으로 메뉴가 닫히도록 수정
- **이미지 최적화**: 정책 사진 부재 시 표시할 기본 플레이스홀더(Placeholder) 일괄 적용 → 지금 카드 뷰가 가독성이 안좋아서 이미지가 있으면 더 나을까 싶음
- ✅ **백엔드 성능 개선**: 쿼리 최적화(`select_related`, `prefetch_related`) 완료
    - PolicyDetailView: `prefetch_related('reviews__user')`
    - bookmark_list: `select_related('policy')`
    - review_list_create: `select_related('user')`
    - PostListView: `select_related('user').prefetch_related('comments')`
    - PostDetailView: `select_related('user').prefetch_related('comments__user')`
    - comment_list: `select_related('user')`
    - my_posts: `prefetch_related('comments')`
- **테스트 코드**: 필터링 로직 및 AI 추천 API 단위/통합 테스트 작성
- **추천 브랜치명**: `fix/common-ui`

## 🗺️ 6. 지도 지원 기관 찾기 (Map Integration)

- ✅ **백엔드 API 완료**: 취업지원기관 CRUD 및 근처 검색 API (`/api/policies/job-centers/`, `/api/policies/job-centers/nearby/`)
- ✅ **경기데이터드림 API 연동**: 취업지원기관 데이터 동기화 완료
- ✅ **거리 계산**: Haversine formula로 정확한 거리 계산 구현
- **프론트엔드 지도 페이지**: 카카오맵 API 연동하여 지도 UI 구현 (다른 팀원 작업 중)
- **마커 표시**: 지도에 취업지원기관 마커 표시 및 클릭 시 상세 정보 표시
- **현재 위치 기반 검색**: 사용자 위치 기반 근처 기관 검색 및 필터링
- **추천 브랜치명**: `feature/job-center-map`