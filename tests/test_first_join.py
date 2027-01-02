import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from mock import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);dev=mkdev(b,False)
    st=lambda g:g.inner_text('#status');cell=lambda g,r,c:g.locator(f'#gWeek td[data-r="{r}"][data-c="{c}"]')
    def put(g,r,c,t): cell(g,r,c).click();g.keyboard.type(t);g.keyboard.press('Enter')
    RULE.update(mode='v3',code='ABCD2345')
    g=dev(viewport=dict(width=390,height=800),has_touch=True,is_mobile=True);login(g,'M1','m1@example.com');g.fill('#joinC','abcd-2345');g.tap('#joinGo');g.wait_for_timeout(900)
    print('after join: join closed',not g.evaluate("joinD.open"),'guide open',g.evaluate("guide.open"),st(g))
    # 손가락으로 밀기
    cdp=g.context.new_cdp_session(g);cdp.send('Input.synthesizeScrollGesture',dict(x=200,y=300,xDistance=-250,yDistance=0,speed=1500));g.wait_for_timeout(900);print('swipe ->',g.evaluate("[...gTrk.children].findIndex(x=>x.classList.contains('on'))"))
    g.tap('#guideX');g.reload();g.wait_for_timeout(700);print('reload: guide',g.evaluate('guide.open'))
    print('ERR',errs);b.close()
