"""시험에서 함께 쓰는 경로와 글꼴. 그림은 OUT 폴더에 저장됩니다."""
import os,shutil,tempfile
HERE=os.path.dirname(os.path.abspath(__file__));INDEX=os.path.join(HERE,'..','index.html')
OUT=os.environ.get('TEST_OUT') or os.path.join(tempfile.gettempdir(),'goal-tests');os.makedirs(OUT,exist_ok=True);OUT+=os.sep
# 크롬이 없으면 None: playwright가 직접 받은 브라우저를 씁니다 (python3 -m playwright install chromium)
CHROME=os.environ.get('CHROME') or next((p for p in map(shutil.which,('google-chrome','google-chrome-stable','chromium','chromium-browser')) if p),None)
# 글꼴(선택): tests 폴더에서 npm install pretendard@1.3.9 를 하면 실제 글꼴로 시험합니다. 없어도 시험은 돌아갑니다
FONT=os.path.join(HERE,'node_modules','pretendard','')
def font(ctx):
    def h(q):
        f=FONT+q.request.url.split('pretendard@1.3.9/')[1].split('?')[0].replace('.min.css','.css')
        q.fulfill(path=f,content_type='text/css' if f.endswith('css') else 'font/woff2',headers={'access-control-allow-origin':'*'}) if os.path.exists(f) else q.abort()
    ctx.route('**/pretendard@1.3.9/**',h)
