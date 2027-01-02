#!/usr/bin/env bash
# 사용법: ./tests/run.sh          모든 시험
#         ./tests/run.sh scroll   이름에 scroll이 들어간 시험만
# 처음 한 번: pip install playwright pillow && python3 -m playwright install chromium  (크롬이 있으면 뒤쪽은 생략)
cd "$(dirname "$0")"; bad=0
for f in test_*${1:-}*.py; do
  out=$(timeout 240 python3 "$f" 2>&1); code=$?
  if [ $code -eq 0 ] && grep -qE '(ERR|errors) ?\[\]|\[\]$' <<<"$out" && ! grep -qE 'Traceback|XX ' <<<"$out"; then echo "통과  $f"; else echo "실패  $f"; tail -8 <<<"$out" | cut -c1-300; bad=1; fi
done
exit $bad
