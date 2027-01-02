import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from mock import *
import layout as m1
from PIL import Image
I=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);dev=mkdev(b);RULE.update(mode='v4',code='X');DB['members/A']={'code':'x','at':1}
    P=dev(viewport=dict(width=1400,height=900));login(P,'A','a@example.com','김');P.wait_for_timeout(500);C=lambda g,r,c=0,t='gWeek':g.locator(f'#{t} td[data-r="{r}"][data-c="{c}"]');V=lambda g,R,c=0,t='gWeek':[C(g,r,c,t).inner_text() for r in R]
    row=lambda g,t='week':g.evaluate(f"[...document.querySelectorAll('#v-{t} .chips [data-chip]')].map(x=>x.dataset.chip+':'+x.className)")
    tst=lambda g:g.inner_text('#toast').replace('\n',' | ')
    print('기본',row(P));A='#v-week [data-again]';P.click(A);print('처음 반복',tst(P))
    C(P,8).click();P.keyboard.type('업무');P.keyboard.press('Enter');P.click(A);P.click(A);P.click(A);print('적고 Enter, 반복 3번',V(P,range(7,14)),P.inner_text(A))
    P.keyboard.type('식사');P.click(A);print('적는 중 반복',V(P,range(11,16)));P.keyboard.type('독서');P.keyboard.press('Enter');print('이어서 입력',V(P,range(11,17)))
    C(P,20).click();C(P,24).click(modifiers=['Shift']);P.click(A);print('여러 칸',V(P,range(19,26)));P.click('#v-week [data-act=undo]');print('한 번에 되돌림',V(P,range(19,26)))
    C(P,20,1).click();P.click('#v-week [data-chip="강의"]');P.click('#v-week [data-chip="강의"]');P.click(A);print('추천',V(P,range(19,25),1));C(P,44).click() if C(P,44).count() else 0
    n=P.locator('#gWeek td[data-c="0"]').count();C(P,n-1).click();P.click(A);P.click(A);print('맨 아래',V(P,[n-2,n-1]),tst(P))
    C(P,30,2).click();P.click('#v-week [data-chip="수면"]');P.click('#v-week [data-cat=rel]');print('추천 직후 분류',tst(P));P.click('#v-week [data-act=undo]')
    # 월간·표준계획
    for t,g in(('month','gMonth'),('template','gTpl')):
        P.evaluate(f"location.hash='{t}'");P.wait_for_timeout(300);C(P,3,1,g).click();P.click(f'#v-{t} [data-again]');P.click(f'#v-{t} [data-chip="강의"]');print(t,V(P,range(3,6),1,g),len(row(P,t)))
    # 자주 쓰는 키워드 정하기
    P.evaluate("location.hash='keywords'");P.wait_for_timeout(300);print('자리',P.evaluate("[...document.querySelectorAll('#favList input')].map(x=>x.value||x.placeholder)"))
    P.fill('#fav-inv-0','세미나');P.keyboard.press('Tab');P.wait_for_timeout(200);print(tst(P),'초점',P.evaluate('document.activeElement.id'));P.keyboard.type('임장');P.keyboard.press('Enter');P.wait_for_timeout(200)
    P.fill('#fav-health-1','세미나');P.keyboard.press('Enter');P.wait_for_timeout(200);print('다른 분류로',tst(P),DB['users/A/goal2027/cfg']['v'] if 0 else P.evaluate("[...document.querySelectorAll('#favList input')].slice(0,8).map(x=>x.value||x.placeholder)"))
    P.fill('#fav-health-0','세미나');P.keyboard.press('Enter');P.wait_for_timeout(200);print('중복',tst(P),P.input_value('#fav-health-0'));P.fill('#fav-rel-0','<b>"x|');P.keyboard.press('Enter');P.wait_for_timeout(200);print('특수문자',P.input_value('#fav-rel-0'),tst(P));P.fill('#fav-rel-0','');P.keyboard.press('Enter');P.wait_for_timeout(1300)
    P.screenshot(path=OUT+'k1.png');print({k:v for k,v in DB['users/A/goal2027/cfg']['v'].items()});P.evaluate("location.hash='week'");P.wait_for_timeout(300);print(row(P));P.screenshot(path=OUT+'k2.png')
    P.reload();P.wait_for_timeout(1200);print('재접속',row(P)[:2],P.inner_text(A))
    for w,cs in((360,'light'),(390,'dark'),(820,'light')):
        g=dev(viewport=dict(width=w,height=780),has_touch=True,is_mobile=True,color_scheme=cs);login(g,'A','a@example.com','김');g.wait_for_timeout(900)
        C(g,16).tap();C(g,16).tap();g.keyboard.type('임장보고서 쓰기');g.tap(A);g.tap(A);print(w,V(g,range(15,20)),'키보드 닫힘',g.evaluate("document.activeElement.tagName"))
        for t in('week','month','template','keywords'):
            g.evaluate(f"location.hash='{t}'");g.wait_for_timeout(300);print(w,t,*g.evaluate(m1.CHK))
            if w<800 or t in('week','keywords'):g.evaluate(f"document.querySelector('#v-{t} '+({t!='keywords' and 1 or 0}?'.chips':'h2')).scrollIntoView({{block:'center'}})" if t!='keywords' else 'scrollTo(0,0)');g.screenshot(path=OUT+'x.png');I.append(Image.open(OUT+'x.png').convert('RGB'))
    print('ERR',errs);b.close()
    c=Image.new('RGB',(3300,1700),'#888');x=y=0
    for f in(OUT+'k1.png',OUT+'k2.png'):c.paste(Image.open(f).convert('RGB').crop((0,0,1400,880)),(x,0));x+=1410
    x=0;y=890
    for i in I:c.paste(i,(x,y)) if x+i.width<3300 else None;x+=i.width+8
    c.save(OUT+'b.png')
