import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from playwright.sync_api import sync_playwright
import re
S=open(INDEX).read();open(OUT+'n.html','w').write(re.sub(r'const FB=\{.*?\};/\*CFG\*/','const FB=null;/*CFG*/',S).replace("route();connect();","window.__c=classify;route();connect();"))
T={'이동/독서/신문':'etc','독서/이동':'inv','경초단 임장':'share','임장 경초단':'inv','세안/준비':'health','세안/수면':'health','하루 복기 / 목실':'inv','경제기사 / 목실 / 감사일기':'inv','가족일정':'rel','개인 일정':'etc','일':'work','야근 후 식사':'work','식사 후 일':'health','일 / 식사':'work','전화임장 준비':'inv','준비, 전화임장':'etc','독서모임':'inv','30평 시세트레킹':'inv','카페 팁 공부':'share','동료 식사':'inv','집안일':'etc','예비군':'none','회사 메일':'work'}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);g=b.new_page(viewport=dict(width=1440,height=760));e=[];g.on('pageerror',lambda x:e.append(str(x)))
    g.goto('file://'+OUT+'n.html#week');g.wait_for_timeout(300)
    bad=[(t,w,g.evaluate('t=>__c(t)',t)) for t,w in T.items() if g.evaluate('t=>__c(t).cat',t)!=w];print('wrong:',bad)
    print([g.evaluate('t=>__c(t).kw',t) for t in('독서모임 후기','전화임장 준비','이동/독서/신문')])
    g.click('[data-act=tpl]');print(g.get_attribute('#gWeek td[data-r="7"][data-c="1"]','class'),g.inner_text('#kSub'),e);b.close()
