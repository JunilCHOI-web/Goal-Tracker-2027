# 시험

`./tests/run.sh`로 모두, `./tests/run.sh scroll`처럼 이름 일부를 주면 그것만 돌립니다. 전부 3~5분 걸립니다.

처음 한 번: `pip install playwright pillow`, 크롬이 없으면 `python3 -m playwright install chromium`. 실제 글꼴로 보려면 `tests` 폴더에서 `npm install pretendard@1.3.9`.

- `mock.py`는 구글 로그인과 Firestore를 흉내 내는 가짜 서버이고, 보안 규칙도 `allow`에 옮겨 두었습니다. 규칙(`invRules`)을 바꾸면 여기도 함께 고칩니다. 실제 계정이나 기록은 건드리지 않습니다.
- `layout.py`의 `CHK`는 화면 밖으로 나간 것, 잘린 글자, 너무 작은 버튼과 글자를 찾습니다. `python3 tests/layout.py`로 모든 화면을 휴대폰 크기로 점검합니다.
- `run.sh`는 오류 없이 끝났는지만 봅니다. 동작이 맞는지는 각 시험이 찍는 내용과 그림(기본 `/tmp/goal-tests/`)을 직접 확인해야 합니다.
- 사용법 그림 장수를 바꾸면 `test_guide_pictures.py`의 `range(15)`, `i<14`, `-15//q`도 바꿉니다.
- "Claude 기록 가져오기"(`cl…`)는 다른 작업 창에서 만든 기능이라 여기에 시험이 없습니다.
- 실제 구글 가입, 실제 아이폰 Safari, 두 계정 사이의 실제 건의 댓글은 이 시험으로 확인되지 않습니다.
