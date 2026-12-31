#!/usr/bin/env bash
# 사용법: ./deploy.sh "바꾼 내용"
# 검사 → 버전 갱신 → 커밋 → main에 올리기. 검사에 걸리면 아무것도 올리지 않습니다.
set -euo pipefail
cd "$(dirname "$0")"
msg="${1:?바꾼 내용을 적어 주세요}"
[ "$(git branch --show-current)" = main ] || { echo "main 브랜치가 아닙니다"; exit 1; }
git fetch -q origin main
[ -z "$(git log --oneline HEAD..origin/main)" ] || { echo "GitHub에 더 새로운 내용이 있습니다. 먼저 git pull 하세요"; exit 1; }
python3 - <<'P'
import re,sys,subprocess,tempfile,datetime
s=open('index.html',encoding='utf-8').read()
def need(ok,t):
    if not ok: sys.exit('검사 실패: '+t)
need(re.search(r'const FB=\{"apiKey":"[^"]+".*?\};/\*CFG\*/',s),'Firebase 설정값이 없습니다')
need("LS='goal2027-v1'" in s and "'goal2027')" in s,'저장 위치(goal2027)가 바뀌었습니다. 기존 기록을 읽지 못합니다')
need(not re.search(r'__cowork|claude-scrollbar|realParent\.postMessage',s),'미리보기 코드가 섞였습니다')
need(s.count('<script>')==1 and s.rstrip().endswith('</html>'),'파일 구조가 깨졌습니다')
js=s[s.index('<script>')+8:s.rindex('</script>')]
f=tempfile.NamedTemporaryFile('w',suffix='.js',delete=False,encoding='utf-8');f.write(js);f.close()
r=subprocess.run(['node','--check',f.name],capture_output=True,text=True);need(r.returncode==0,'코드 문법 오류\n'+r.stderr)
v=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y%m%d.%H%M%S')
s,n=re.subn(r"const VER='[^']*';/\*VER\*/",f"const VER='{v}';/*VER*/",s);need(n==1,'버전 표시가 없습니다')
open('index.html','w',encoding='utf-8').write(s);print('버전',v)
P
if [ "$(sed -n '/^const NEWS=/,/^];/p' index.html)" = "$(git show HEAD:index.html | sed -n '/^const NEWS=/,/^];/p')" ]; then echo "참고: 업데이트 소식(NEWS)에 추가한 내용이 없습니다"; fi
git add -A && git commit -qm "$msg" && git push -q origin main
git fetch -q origin main && [ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" ] && echo "올렸습니다: $(git log -1 --format='%h %s')"
