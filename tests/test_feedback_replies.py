import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from mock import *
import layout as m1
from PIL import Image
I=[]
def shot(g,n=None):g.screenshot(path=OUT+'x.png');I.append(Image.open(OUT+'x.png').convert('RGB'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);dev=mkdev(b);ph=dict(viewport=dict(width=360,height=740),has_touch=True,is_mobile=True);pc=dict(viewport=dict(width=1100,height=800))
    for u in('A','B'):DB['members/'+u]={'code':'x','at':1}
    # 옛 규칙에서도 문제없이
    RULE.update(mode='v3',code='X');A=dev(**ph);login(A,'A','a@example.com','김회원');A.wait_for_timeout(700);A.tap('#fbBtn');print('옛 규칙: 탭 숨김',A.is_hidden('#fbS'));A.fill('#fbX','표 글자를 크게 <b>보고</b> 싶어요');A.tap('#fbGo');A.wait_for_timeout(500);print([v for k,v in DB.items() if k.startswith('feedback')])
    O=dev(**pc);login(O,'O',OWN,'최운영');O.evaluate("location.hash='admin'");O.wait_for_timeout(700);print('배지',O.inner_text('#fbN'),O.inner_text('#adFT'))
    O.fill('.rep textarea','답');O.click('.rep button');O.wait_for_timeout(300);print('옛 규칙 답글:',O.inner_text('#toast'))
    # 새 규칙
    RULE['mode']='v4';O.fill('.rep textarea','다음 주에 크게 바꿔 볼게요!\n감사합니다 <i>x</i>');O.click('.rep button');O.wait_for_timeout(600);print('답글 뒤',O.is_hidden('#fbN'),O.inner_text('#adF').replace('\n',' | '));O.screenshot(path=OUT+'o1.png',full_page=True)
    A.reload();A.wait_for_timeout(1500);print('팝업',A.evaluate('fbD.open'),A.inner_text('#fbT'),A.inner_text('#fbL').replace('\n',' | '),A.evaluate("fbL.querySelectorAll('i:not(.chip),p b').length"));shot(A)
    A.wait_for_timeout(1600);print('본 뒤',A.is_hidden('#fbB'),A.inner_text('#fbL .chip'),A.evaluate("document.documentElement.scrollWidth-innerWidth"),{k:list(v) for k,v in DB.items() if k.startswith('feedback')})
    A.fill('#fbL textarea','고맙습니다! 굵기도 되나요?');A.tap('#fbL .rep button');A.wait_for_timeout(600);print('사용자 댓글',A.inner_text('#fbL').replace('\n',' | '),A.inner_text('#toast'));shot(A)
    A.tap('[data-fs=new]');shot(A);A.tap('#fbF [data-fbc]');A.reload();A.wait_for_timeout(1200);print('다시 접속: 팝업 없음',not A.evaluate('fbD.open'))
    O.click('#adRe');O.wait_for_timeout(700);print('운영자',O.inner_text('#fbN'),O.inner_text('#adF .chip'))
    O.click('[data-fdone]');O.wait_for_timeout(300);print('처리',O.inner_text('#adF').replace('\n',' | '));O.click('[data-fshow]');O.wait_for_timeout(500);print('펼침',O.evaluate("document.querySelectorAll('#adF .talk>div').length"));O.screenshot(path=OUT+'o2.png',full_page=True)
    A.tap('#fbBtn');A.wait_for_timeout(300);A.tap('[data-fs=mine]');A.wait_for_timeout(500);print('처리 상태 A(재접속 전)',A.inner_text('#fbL .chip'));A.fill('#fbL textarea','하나 더요');A.tap('#fbL .rep button');A.wait_for_timeout(500);O.click('#adRe');O.wait_for_timeout(700);print('댓글로 다시 열림',O.inner_text('#fbN'),O.inner_text('#adF .chip'))
    # 사용 중 도착: 작성 중이면 창 대신 알림
    O.fill('.rep textarea','두 번째 답');O.click('.rep button');O.wait_for_timeout(500);A.tap('#fbM [data-fbc]');A.evaluate("(()=>{const d=Date.now;Date.now=()=>d()+7e5;document.dispatchEvent(new Event('visibilitychange'))})()");A.wait_for_timeout(500);print('알림',A.inner_text('#toast').replace('\n',' | '),A.inner_text('#fbB'));A.tap('#fbBtn');A.wait_for_timeout(400);print('버튼→내 건의',A.is_visible('#fbM'));A.tap('#fbM [data-fbc]')
    # 다른 회원은 못 봄
    B=dev(**ph);login(B,'B','b@example.com','이회원');B.wait_for_timeout(700);fid=[k.split('/')[1] for k in DB if k.startswith('feedback')][0]
    T=lambda g,js:g.evaluate("async js=>{try{await (new Function('F','return (async()=>{'+js+'})()'))(await import('https://www.gstatic.com/firebasejs/13.5.1/firebase-firestore.js'));return'허용'}catch(e){return e.code||String(e)}}",js)
    print('B: 목록',T(B,"await F.getDocs(F.collection({},'feedback'))"),'댓글 읽기',T(B,f"await F.getDocs(F.collection({{}},'feedback','{fid}','replies'))"),'댓글 쓰기',T(B,f"await F.addDoc(F.collection({{}},'feedback','{fid}','replies'),{{own:false,text:'x',at:F.serverTimestamp()}})"))
    print('A: 운영자 사칭',T(A,f"await F.addDoc(F.collection({{}},'feedback','{fid}','replies'),{{own:true,text:'x',at:F.serverTimestamp()}})"),'글 고치기',T(A,f"await F.updateDoc(F.doc({{}},'feedback','{fid}'),{{text:'x'}})"),'rBy 조작',T(A,f"await F.updateDoc(F.doc({{}},'feedback','{fid}'),{{rBy:'o',rAt:F.serverTimestamp()}})"))
    # 로그아웃하면 비움, 삭제하면 댓글까지
    A.tap('#logout');A.wait_for_timeout(300);print('로그아웃 뒤 배지',A.is_hidden('#fbB'));O.click('#adRe');O.wait_for_timeout(500);O.click('[data-fdel]');O.click('[data-fdel]');O.wait_for_timeout(500);print('삭제 뒤',[k for k in DB if k.startswith('feedback')])
    for t in('admin',):
        g=dev(**{**ph,'color_scheme':'dark'});DB['feedback/z']=dict(uid='A',name='김회원',email='a@example.com',text='달력에 공휴일이 더 있으면 좋겠어요',where='월간 화면',at=1798700000000,done=False,rBy='u',rAt=1798700900000,n=2);DB['feedback/z/replies/1']=dict(own=True,text='어떤 날이 빠졌나요?',at=1798700500000);DB['feedback/z/replies/2']=dict(own=False,text='임시공휴일이요',at=1798700900000)
        login(g,'O',OWN,'최운영');g.evaluate("location.hash='admin'");g.wait_for_timeout(900);print(g.evaluate(m1.CHK));g.evaluate("adFT.scrollIntoView()");shot(g)
    print('ERR',errs);b.close()
    o=Image.open(OUT+'o1.png').convert('RGB');o=o.crop((0,300,1100,min(o.height,1040)));W=370*len(I)+780;c=Image.new('RGB',(W,740),'#888');x=0
    for i in I:c.paste(i,(x,0));x+=370
    o=o.resize((770,o.height*770//1100));c.paste(o,(x,0));c.save(OUT+'a.png')
