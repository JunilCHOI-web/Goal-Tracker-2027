import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
import http.server,threading,route,json,os
from playwright.sync_api import sync_playwright
class Q(http.server.BaseHTTPRequestHandler):
    def do_GET(s): s.send_response(200);s.send_header('content-type','text/html; charset=utf-8');s.end_headers();s.wfile.write(open(INDEX,'rb').read())
    def log_message(s,*a): pass
v=http.server.ThreadingHTTPServer(('127.0.0.1',8517),Q);threading.Thread(target=v.serve_forever,daemon=True).start()
# 예시 기록
import datetime as D
docs={}
T={0:'임장보고서',1:'업무',2:'이동/독서',3:'식사',4:'강의',5:'가족 여행',6:'수면',7:'전화임장/시세트래킹',8:'경초단'}
for w in ['20261227','20270103']:
    s=D.datetime.strptime(w,'%Y%m%d');d=docs['w'+w]={}
    for i in range(7):
        k=(s+D.timedelta(i)).strftime('%Y%m%d')
        for g in range(3): d[f'p{k}g{g}']=['임장보고서 마무리하기','독서 30분','가족 식사'][g]
        for x in range(48):
            d[f'p{k}s{x}']=T[(x//4+i)%9]
            if i<5 and x%7: d[f'a{k}s{x}']=T[(x//4+i)%9]
        if i<5: d[f'a{k}g0']='임장보고서 마무리하기'
docs['m202701']={'f1t':'구로·금천 임장보고서 완성하기','f1d':'2027-01-31','f1c':'3','f1n':'10','f2t':'독서 2권','f2n':'2','f3t':'칼럼 쓰기','f3x':'1'}
seed=json.dumps({'docs':docs,'dirty':{}})
CHK='''()=>{const W=document.documentElement.clientWidth,out=[],vis=e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return r.width&&r.height&&c.visibility!='hidden'&&c.opacity!='0'};
const scr=e=>{for(let p=e.parentElement;p&&p!=document.body;p=p.parentElement){if(/auto|scroll/.test(getComputedStyle(p).overflowX))return true}return false};
for(const e of document.querySelectorAll('header *,main *,dialog[open] *')){if(!vis(e)||e.id=='ed')continue;const r=e.getBoundingClientRect(),t=(e.innerText||e.value||'').trim().slice(0,24),n=e.tagName+(e.id?'#'+e.id:'');
 if((r.right>W+1||r.left<-1)&&!scr(e))out.push('밖으로 '+n+' '+t+' '+Math.round(r.left)+'~'+Math.round(r.right));
 if(/^(BUTTON|SELECT|INPUT|A|LABEL)$/.test(e.tagName)&&!e.closest('.g')&&r.height<28)out.push('낮음 '+n+' '+t+' '+Math.round(r.height));
 if(e.children.length==0&&t&&parseFloat(getComputedStyle(e).fontSize)<12)out.push('작은 글자 '+n+' '+t+' '+getComputedStyle(e).fontSize);
 if(/^(INPUT|SELECT|TEXTAREA)$/.test(e.tagName)&&e.type!='checkbox'&&parseFloat(getComputedStyle(e).fontSize)<16)out.push('확대됨 '+n+' '+getComputedStyle(e).fontSize);
 if(/^(BUTTON|B|SPAN|H2|H3|P|DD|DT)$/.test(e.tagName)&&!e.closest('.g')&&e.scrollWidth>e.clientWidth+1&&e.clientWidth&&getComputedStyle(e).display!='inline')out.push('잘림 '+n+' '+t+' '+e.scrollWidth+'>'+e.clientWidth)}
return [document.documentElement.scrollWidth-W,[...new Set(out)].slice(0,14)]}'''
if __name__=='__main__':
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME)
    for n,w,h,cs in [('s',360,740,'light'),('m',390,844,'light'),('d',390,844,'dark'),('l',430,932,'light'),('land',844,390,'light')]:
        c=b.new_context(viewport=dict(width=w,height=h),device_scale_factor=2,has_touch=True,is_mobile=True,color_scheme=cs);route.font(c);c.route('https://www.gstatic.com/**',lambda q:q.abort())
        c.add_init_script('if(!localStorage["goal2027-v1"])localStorage["goal2027-v1"]='+json.dumps(seed))
        g=c.new_page();er=[];g.on('pageerror',lambda x:er.append(str(x)));g.goto('http://localhost:8517/#week');g.wait_for_timeout(900)
        for t in ['month','week','diary','stats','template','keywords']:
            g.evaluate(f"location.hash='{t}'");g.wait_for_timeout(350);print(n,w,t,*g.evaluate(CHK));g.screenshot(path=OUT+f'm_{n}_{t}.png',full_page=True)
        g.click('#guideBtn');print(n,'guide',*g.evaluate(CHK));g.click('#guideX')
        g.evaluate("document.querySelector('#joinD').showModal()");print(n,'join',*g.evaluate(CHK));g.screenshot(path=OUT+f'm_{n}_join.png');g.evaluate("document.querySelector('#joinD').close()")
        print(n,'err',er,g.evaluate("document.fonts.check('16px \"Pretendard Variable\"','가나다')"))
    b.close()
