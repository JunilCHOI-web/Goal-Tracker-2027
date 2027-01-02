import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from mock import *
import layout as m1
from PIL import Image
I=[]
def shot(g):g.screenshot(path=OUT+'x.png');I.append(Image.open(OUT+'x.png').convert('RGB'))
S="newsD.open";K="localStorage.getItem('goal2027-news')"
def seen(g,n):g.evaluate(f"localStorage.setItem('goal2027-news',{n})");g.reload();g.wait_for_timeout(1300)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);dev=mkdev(b);ph=dict(viewport=dict(width=360,height=640),has_touch=True,is_mobile=True)
    DB['members/A']={'code':'x','at':1};RULE.update(mode='v4',code='X')
    N=None;A=dev(**ph);N=int(A.evaluate('localStorage.getItem("goal2027-news")'));print('처음 온 사람: 창 없음',not A.evaluate(S),N)
    login(A,'A','a@example.com','김');A.reload();A.wait_for_timeout(800);print('같은 버전: 창 없음',not A.evaluate(S))
    seen(A,N-1);print('한 버전',A.evaluate(S),A.inner_text('#newsD').replace('\n',' | '),'활성',A.evaluate('document.activeElement.id'));shot(A)
    A.reload();A.wait_for_timeout(900);print('안 닫고 새로고침: 다시 뜸',A.evaluate(S),A.evaluate(K))
    A.tap('#newsOk');A.wait_for_timeout(200);print('닫음',not A.evaluate(S),A.evaluate(K),A.evaluate('typeof document.querySelector("dialog[open]")=="object"&&!document.querySelector("dialog[open]")'));A.reload();A.wait_for_timeout(900);print('다시 안 뜸',not A.evaluate(S))
    for v in(3,12):
        seen(A,N-v);print(v,'개',A.evaluate("newsPop.querySelectorAll('.nw').length"),A.inner_text('#newsP'),A.evaluate("(()=>{const o=newsOk.getBoundingClientRect(),d=newsD.getBoundingClientRect();return[o.bottom<=d.bottom,d.bottom<=innerHeight,d.top>=0,newsPop.scrollTop,newsPop.scrollWidth<=newsPop.clientWidth,document.documentElement.scrollWidth<=innerWidth]})()"));shot(A)
    A.keyboard.press('Escape');A.wait_for_timeout(200);print('Esc',not A.evaluate(S),A.evaluate(K))
    # 답글 알림과 순서
    DB['feedback/z']=dict(uid='A',name='김',email='a@example.com',text='건의',where='',at=1798700000000,done=False,rBy='o',rAt=1798700900000,n=1);DB['feedback/z/replies/1']=dict(own=True,text='답',at=1798700500000)
    seen(A,N-1);print('소식 먼저',A.evaluate(S),not A.evaluate('fbD.open'),A.is_hidden('#toast'));A.tap('#newsOk');A.wait_for_timeout(400);print('그다음 답글',A.evaluate('fbD.open'),A.inner_text('#fbT'))
    # 가입 전 계정
    B=dev(**ph);login(B,'B','b@example.com','이');seen(B,N-1);print('가입 전: 코드 창만',B.evaluate('joinD.open'),not B.evaluate(S))
    # 로그아웃 상태, 큰 화면, 어두운 화면
    C=dev(viewport=dict(width=820,height=1180),color_scheme='dark');seen(C,N-2);print('로그인 전',C.evaluate(S));shot(C)
    D=dev(viewport=dict(width=1400,height=600));seen(D,N-1);D.keyboard.press('Enter');D.wait_for_timeout(200);print('Enter로 닫힘',not D.evaluate(S));D.evaluate("location.hash='keywords'");D.wait_for_timeout(300);print(D.inner_text('#newsList')[:80].replace('\n',' | '))
    b.close()
    b=p.chromium.launch(executable_path=CHROME);dev=mkdev(b,False)
    for w in(360,390):
        G=dev(viewport=dict(width=w,height=740),has_touch=True,is_mobile=True);G.tap('#guideBtn');G.wait_for_timeout(200);o=G.evaluate("[...gToc.options].find(o=>o.text.includes('업데이트')).value");G.select_option('#gToc',o);G.wait_for_timeout(1500);shot(G)
    print('ERR',errs);b.close()
c=Image.new('RGB',(sum(min(i.width,500) for i in I)+60,760),'#888');x=0
for i in I:
    if i.width>500:i=i.resize((500,i.height*500//i.width))
    c.paste(i,(x,0));x+=i.width+8
c.save(OUT+'a.png')
