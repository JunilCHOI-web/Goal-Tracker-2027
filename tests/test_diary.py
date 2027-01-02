import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from mock import *
import layout as m1,base64,io
from PIL import Image
# 날짜를 2027-01-13(수) 낮으로 고정하고, 주간 예시 기록 위에서 봅니다
def seed(g,uid,extra={}):
    docs={k:dict(v) for k,v in m1.docs.items()}
    for a,z in (('20261227','20270110'),('20270103','20270117')):
        s=m1.D.datetime.strptime(a,'%Y%m%d');t=m1.D.datetime.strptime(z,'%Y%m%d')
        docs['w'+z]={k[0]+(t+(m1.D.datetime.strptime(k[1:9],'%Y%m%d')-s)).strftime('%Y%m%d')+k[9:]:v for k,v in m1.docs['w'+a].items() if z=='20270110' or k[0]=='p'}
    docs.update(extra)
    for k,v in docs.items(): DB[f'users/{uid}/goal2027/{k}']={'v':v}
    g.wait_for_timeout(600)
def need(ok,t): print('ok ' if ok else 'XX ',t)
TXT={'good':'임장보고서를 끝까지 마무리했다.\n\n아침 6시에 일어나 강의를 들었다.','next':'자기 전에 내일 할 일 3가지를 적어 둔다. '*8,'thx':'늘 응원해 주는 가족에게 감사합니다. 😊'}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);dev0=mkdev(b);RULE.update(mode='v3',code='X')
    def dev(at='2027-01-13T12:00:00',**k):
        g=dev0(**k);g.clock.set_fixed_time(at);g.reload();g.wait_for_timeout(400);return g
    val=lambda g:g.evaluate("['good','next','thx'].map(f=>document.querySelector('#j-'+f).value)");J=lambda k:DB['users/D1/goal2027/j202701']['v'].get('d'+k);date=lambda g:g.inner_text('#jDate')
    P=dev(viewport=dict(width=1400,height=900));login(P,'D1',OWN,'최운영');seed(P,'D1');P.click('nav a[href="#diary"]');P.wait_for_timeout(200)
    need(date(P)=='1월 13일 수요일','오늘 날짜 '+date(P));need(P.inner_text('#ja0').count('표가 들어갑니다')==2 and '1월 10일~1월 13일' in P.inner_text('#ja1'),'1, 2번 기간')
    for f,t in TXT.items(): P.fill('#j-'+f,t)
    P.wait_for_timeout(2200);D0=DB['users/D1/goal2027/j202701']['v'];need(all(D0['d20270113'+f]==t for f,t in TXT.items()),'계정에 저장');need(P.locator('#jCal .has').count()==1,'달력 표시')
    P.click('#jPrev');need(val(P)==['','',''],'전날은 빈 일기');P.fill('#j-thx','어제의 감사');P.click('#jNow');P.wait_for_timeout(1500);need(val(P)==list(TXT.values()) and J('20270112thx')=='어제의 감사','날짜를 옮겨도 섞이지 않음')
    P.click('[data-jd="20270112"]');need(val(P)[2]=='어제의 감사','달력에서 열기');P.click('#jNow')
    # 쓰는 도중 다른 기기의 변경이 와도 쓰던 글은 그대로, 다른 칸은 새로 받음
    P.click('#j-good');P.keyboard.press('Control+End');P.keyboard.type(' 쓰는 중');DB['users/D1/goal2027/j202701']['v']['d20270113thx']='다른 기기에서 고침';P.wait_for_timeout(500);need(val(P)[0].endswith('쓰는 중') and val(P)[2]=='다른 기기에서 고침','다른 기기와 함께 쓰기 '+str(val(P)[2]))
    P.fill('#j-good',TXT['good']);P.fill('#j-thx',TXT['thx']);P.evaluate("location.hash='week'");P.wait_for_timeout(1500);need(J('20270113good')==TXT['good'],'화면을 옮기면 바로 저장')
    P.keyboard.press('Control+z');P.evaluate("location.hash='diary'");P.wait_for_timeout(200);need(val(P)==list(TXT.values()),'되돌리기가 일기를 건드리지 않음');P.screenshot(path=OUT+'d_pc.png')
    P.click('#jSave');P.wait_for_selector('#shot[open]');P.wait_for_timeout(300);need(P.evaluate("shot.classList.contains('long')&&shotBox.scrollHeight>shotBox.clientHeight"),'긴 이미지는 창 안에서 밀어 봄');P.screenshot(path=OUT+'d_pc_shot.png')
    P.evaluate("()=>{window.__b=null;navigator.clipboard.write=async i=>{const x=await i[0].getType('image/png');window.__b=await new Promise(r=>{const f=new FileReader;f.onload=()=>r(f.result);f.readAsDataURL(x)})}}")
    with P.expect_download() as dl: P.click('#shotSave')
    need(dl.value.suggested_filename=='2027_1월_13일_감사일기.png','저장 이름 '+dl.value.suggested_filename)
    P.click('#shotCopy');P.wait_for_timeout(600);im=Image.open(io.BytesIO(base64.b64decode(P.evaluate('window.__b').split(',')[1])));im.save(OUT+'d_image.png');need(im.height>im.width*3 and im.width*im.height<=15.5e6,f'이미지 {im.size}')
    P.evaluate("openShot(new Blob(['x']),'표')");need(not P.evaluate("shot.classList.contains('long')"),'표 미리보기는 그대로');P.click('#shotClose')
    # 표준 백업에 일기가 들어가고 되살아남
    P.evaluate("location.hash='keywords'")
    with P.expect_download() as dl: P.click('#bkSave')
    bk=open(dl.value.path(),encoding='utf-8').read();P.evaluate("location.hash='diary'");P.fill('#j-thx','');P.evaluate("location.hash='keywords'");P.wait_for_timeout(1300);need(J('20270113thx') is None,'지운 글');P.set_input_files('#bkFile',dict(name='b.json',mimeType='application/json',buffer=bk.encode()));P.wait_for_timeout(1500);need(J('20270113thx')==TXT['thx'],'백업 되살리기')
    # 길게 쓴 글, 빈 일기, 새벽, 한 해의 처음과 끝
    P.evaluate("location.hash='diary'");P.wait_for_timeout(200)
    for f in TXT: P.fill('#j-'+f,'가나다라 마바사 '*330)
    P.click('#jSave');P.wait_for_selector('#shot[open]');n=P.evaluate("(async()=>{const i=document.querySelector('#shotImg');await i.decode();return[i.naturalWidth,i.naturalHeight]})()");need(n[0]*n[1]<=15.5e6 and n[1]<=16000,f'긴 글 이미지 {n}');P.click('#shotClose')
    for at,want in (('2027-01-14T00:30:00','1월 13일 수요일'),('2027-01-14T05:01:00','1월 14일 목요일'),('2026-12-20T12:00:00','12월 27일 일요일'),('2028-01-05T12:00:00','1월 1일 토요일')):
        g=dev(at,viewport=dict(width=1200,height=800));g.evaluate("location.hash='diary'");g.wait_for_timeout(200);need(date(g)==want,at+' '+date(g));g.click('#jSave');g.wait_for_selector('#shot[open]');g.context.close()
    for w,cs in ((320,'light'),(360,'light'),(390,'dark'),(820,'light')):
        g=dev(viewport=dict(width=w,height=780),has_touch=True,is_mobile=True,color_scheme=cs);login(g,'P%d'%w,OWN,'최운영');seed(g,'P%d'%w,{'j202701':{'d20270113'+f:t for f,t in TXT.items()}|{'d20270105thx':'감사'}});g.evaluate("location.hash='diary'");g.wait_for_timeout(300);print(w,*g.evaluate(m1.CHK),'메뉴',g.evaluate("(()=>{const n=document.querySelector('nav');return[n.scrollWidth-n.clientWidth,n.offsetHeight]})()"));g.screenshot(path=OUT+f'd_{w}.png',full_page=True)
        g.tap('#jSave');g.wait_for_selector('#shot[open]');g.wait_for_timeout(300);print(w,'창',*g.evaluate(m1.CHK));g.screenshot(path=OUT+f'd_{w}_shot.png');g.tap('#shotClose')
        for t in('week','month'):g.evaluate(f"location.hash='{t}'");g.wait_for_timeout(300);g.evaluate('scrollTo(0,0)');g.screenshot(path=OUT+f'd_{w}_{t}.png')
    print('ERR',errs);b.close()
