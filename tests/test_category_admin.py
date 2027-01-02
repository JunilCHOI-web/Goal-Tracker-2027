import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from mock import *
import mock,layout as m1
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);dev=mkdev(b)
    st=lambda g:g.inner_text('#status');cell=lambda g,r,c,t='#gWeek':g.locator(f'{t} td[data-r="{r}"][data-c="{c}"]')
    T=lambda g:g.inner_text('#toast').replace('\n',' | ')
    def kw(g,c): return g.evaluate("c=>kws(c)",c) if False else None
    O=dev(viewport=dict(width=1400,height=900));login(O,'OWNER',OWN,'최운영');O.goto(U+'#week');O.wait_for_timeout(500)
    # --- 분류 버튼 (마우스)
    cls=lambda g,r,c:(cell(g,r,c).get_attribute('class') or '').strip()
    cell(O,8,0).click();O.keyboard.type('세미나');O.keyboard.press('Enter');print('1 before',repr(cls(O,8,0)));O.click('#v-week .cbar [data-cat=share]');print('1 enter->분류',cls(O,8,0),T(O))
    cell(O,9,0).click();O.keyboard.type('세미나 준비');O.keyboard.press('Enter');print('2 다음 입력',cls(O,9,0))
    cell(O,10,0).click();O.keyboard.type('필사');O.click('#v-week .cbar [data-cat=health]');print('3 입력 중 클릭',cell(O,10,0).inner_text(),cls(O,10,0),'pressed',O.get_attribute('#v-week .cbar [data-cat=health]','aria-pressed'))
    O.click('#v-week .cbar [data-cat=rel]');print('4 다른 분류로',cls(O,10,0),T(O));O.keyboard.press('Control+z');print('4 undo',cls(O,10,0))
    cell(O,12,0).click();O.keyboard.type('산');O.keyboard.press('Enter');O.click('#v-week .cbar [data-cat=health]');cell(O,13,0).click();O.keyboard.type('생산');O.keyboard.press('Enter');print('5 한 글자',cls(O,12,0),repr(cls(O,13,0)))
    cell(O,14,0).click();O.keyboard.type('이동/독서');O.keyboard.press('Enter');cell(O,15,0).click();O.keyboard.type('이동');O.keyboard.press('Enter');cell(O,14,0).click();O.click('#v-week .cbar [data-cat=inv]');print('6 묶음',cls(O,14,0),'이동은 그대로',cls(O,15,0))
    cell(O,20,0).click();O.click('#v-week .cbar [data-cat=inv]');print('7 빈 칸',T(O));cell(O,15,0).click();O.click('#v-week .cbar [data-cat=etc]');print('8 이미',T(O))
    for r,t in((22,'가나'),(23,'다라')): cell(O,r,0).click();O.keyboard.type(t);O.keyboard.press('Enter')
    cell(O,22,0).click();cell(O,23,0).click(modifiers=['Shift']);O.click('#v-week .cbar [data-cat=work]');print('9 여러 칸',cls(O,22,0),cls(O,23,0),T(O));O.locator('#toast button').click();print('9 undo',cls(O,22,0),cls(O,23,0))
    O.screenshot(path=OUT+'w1.png')
    O.goto(U+'#keywords');O.wait_for_timeout(300);x=O.inner_text('#kwList');print('키워드 탭',all(k in x for k in('세미나','필사','"산"','이동/독서')))
    O.goto(U+'#month');O.wait_for_timeout(300);cell(O,1,1,'#gMonth').click();O.keyboard.type('봉사');O.keyboard.press('Enter');O.click('#v-month .cbar [data-cat=share]');print('월간',cls(O,1,1) if 0 else cell(O,1,1,'#gMonth').get_attribute('class'));O.screenshot(path=OUT+'mo1.png')
    # --- 규칙 게시 전 관리자
    print('nav admin',O.is_visible('#navAdmin'));O.click('#navAdmin');O.wait_for_timeout(300);print('old rules:',O.inner_text('#adMsg'),O.is_visible('#adKpi'),O.is_visible('#invBox'));O.click('#invNew');RULE.update(mode='v3',code=O.inner_text('#invCode').replace('-',''));code=RULE['code'];O.reload();O.wait_for_timeout(3700)
    print('owner profile',{k:v for k,v in DB.get('profiles/OWNER',{}).items() if k not in('last',)})
    # --- 스터디원
    A=dev(viewport=dict(width=360,height=740),has_touch=True,is_mobile=True);A.click('#fbBtn');print('로그아웃 건의',T(A));login(A,'A','aaa@example.com','김하나');A.fill('#joinC',code);A.click('#joinGo');A.wait_for_timeout(700);print('A',st(A),'admin nav',A.is_visible('#navAdmin'));A.screenshot(path=OUT+'a0.png')
    cell(A,8,0).scroll_into_view_if_needed();cell(A,8,0).tap();cell(A,8,0).tap();A.keyboard.type('재능기부');A.locator('#v-week .cbar [data-cat=share]').tap();A.wait_for_timeout(200);print('터치 분류',cell(A,8,0).inner_text(),cls(A,8,0),T(A))
    A.wait_for_timeout(3300);print('A profile',DB.get('profiles/A'))
    A.tap('#fbBtn');A.fill('#fbX','표 글자를 조금 더 크게 보고 싶어요.\n<b>그리고</b> 고맙습니다!');A.screenshot(path=OUT+'a1.png');A.tap('#fbGo');A.wait_for_timeout(400);print('보냄',T(A),A.evaluate('fbD.open'),[v for k,v in DB.items() if k.startswith('feedback')])
    A.goto(U+'#admin');A.wait_for_timeout(900);print('A가 #admin 접근',A.evaluate('location.hash'),A.is_visible('#v-admin'));A.evaluate("location.hash='admin'");A.wait_for_timeout(600);print('A 다시(week여야 함)',A.evaluate('location.hash'),A.is_visible('#v-admin'))
    print('A 직접 읽기',rpc(json.dumps({'u':{'uid':'A','email':'aaa@example.com'},'op':'list','path':'profiles'})),rpc(json.dumps({'u':{'uid':'A','email':'aaa@example.com'},'op':'list','path':'feedback'})))
    # 옛 버전 사용자(프로필 없음)와 많은 사용자
    now=int(time.time()*1000);DB['members/OLDUSER']={'code':code,'at':now-864e5}
    d=O.evaluate('pday()') if False else None
    for i,(n,e) in enumerate([('박두리','bbb.long.address.name@example.com'),('이세찬','c@example.com'),(None,'nameless@example.com')]):
        DB[f'members/U{i}']={'code':code,'at':now-864e5*(i+3)};DB[f'profiles/U{i}']={'name':n or '','email':e,'last':now-864e5*(i*5+1),'ver':11,'docs':12,'bytes':90000*(i+1),'u':{},'m':{}}
    pd=list(DB['profiles/A']['u'])[0];DB['profiles/U0']['u']={pd:{'r':37000,'w':900}};DB['profiles/U0']['m']={pd[:6]:{'b':1.6e9}}
    O.goto(U+'#admin');O.reload();O.wait_for_timeout(900);print('badge',O.inner_text('#fbN'));print(O.inner_text('#v-admin')[:1500]);O.screenshot(path=OUT+'ad1.png',full_page=True)
    O.click('[data-fdone]');O.wait_for_timeout(200);print('done',O.inner_text('#adF').replace('\n',' '),O.is_visible('#fbN'));O.click('[data-fdel]');print(O.inner_text('[data-fdel]'));O.click('[data-fdel]');O.wait_for_timeout(200);print('del',O.inner_text('#adF'),[k for k in DB if 'feedback' in k])
    # 휴대폰에서 관리자
    DB['feedback/z']={'uid':'A','name':'김하나','email':'aaa@example.com','text':'통계에서 월별로도 보고 싶어요','where':'통계 화면, 휴대폰, 버전 11','at':now,'done':False}
    for w,cs in((360,'light'),(390,'dark')):
        P=dev(viewport=dict(width=w,height=780),has_touch=True,is_mobile=True,color_scheme=cs);login(P,'OWNER',OWN,'최운영');P.wait_for_timeout(300)
        for t in('week','month','admin'):
            P.evaluate(f"location.hash='{t}'");P.wait_for_timeout(500);print(w,t,*P.evaluate(m1.CHK));P.screenshot(path=OUT+f'p{w}_{t}.png',full_page=t=='admin')
    print('ERR',errs);b.close()
