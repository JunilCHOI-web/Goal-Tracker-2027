import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from mock import *
AL="(id)=>{const w=document.getElementById(id),h=w.previousElementSibling,a=[...h.querySelectorAll('tr:last-child>*')],b=[...w.querySelectorAll(id=='gMonth'?'tbody tr:first-child>*':'tr:last-child>*')];return[w.scrollLeft,h.scrollLeft,Math.max(...a.map((x,i)=>Math.abs(x.getBoundingClientRect().left-b[i].getBoundingClientRect().left))),Math.round(h.getBoundingClientRect().bottom-w.getBoundingClientRect().top)]}"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);dev=mkdev(b)
    for w,h,t in((360,640,1),(390,844,1),(820,1180,1),(1000,700,0),(1180,820,0),(1440,800,0)):
        g=dev(viewport=dict(width=w,height=h),has_touch=bool(t),is_mobile=bool(t))
        for tab,id,ms in(('week','gWeek',('day','p','a','both')),('month','gMonth',('p','both')),('template','gTpl',('',))):
            g.evaluate(f"location.hash='{tab}'");g.wait_for_timeout(120)
            for m in ms:
                if m:g.evaluate(f"document.querySelector('#v-{tab} .seg [data-m={m}]').click()")
                R=[]
                for x in(0,90,9999):
                    g.evaluate(f"{id}.scrollLeft={x}");g.wait_for_timeout(60);R.append(g.evaluate(AL,id))
                ok=all(abs(r[0]-r[1])<1 and r[2]<.6 for r in R);print(w,tab,m,'날짜 줄 맞음' if ok else 'XX '+str(R),'끝까지',R[-1][0],'페이지 밖',g.evaluate("document.documentElement.scrollWidth-innerWidth"))
        if not t:
            g.evaluate("location.hash='week'");g.wait_for_timeout(100);g.evaluate("document.querySelector('#wMode [data-m=both]').click();gWeek.scrollLeft=0");g.click('#gWeek td[data-r="5"][data-c="0"]');bad=0
            V="(()=>{const x=document.querySelector('#gWeek .act').getBoundingClientRect(),w=gWeek.getBoundingClientRect(),L=gWeek.querySelector('.tm').getBoundingClientRect().right;return x.left>=L-1&&x.right<=w.right+1})()"
            for k in['ArrowRight']*13+['ArrowLeft']*13:g.keyboard.press(k);z=g.evaluate(V);bad+=not z;z or print('   걸림',k,g.evaluate("(()=>{const x=document.querySelector('#gWeek .act').getBoundingClientRect(),w=gWeek.getBoundingClientRect();return[x.left,x.right,w.left,w.right,gWeek.querySelector('.tm').getBoundingClientRect().right,gWeek.scrollLeft]})()"))
            print('  방향키 좌우 가려짐',bad)
        g.context.close()
    g=dev(viewport=dict(width=360,height=640),has_touch=True,is_mobile=True);g.tap('#wMode [data-m=a]');g.evaluate("gWeek.scrollLeft=160;document.querySelector('#gWeek td[data-r=\"30\"]').scrollIntoView({block:'center'})");g.wait_for_timeout(100);y=g.evaluate('scrollY')
    q=g.locator('#gWeek td[data-r="30"][data-c="4"]');q.tap();q.tap();g.keyboard.type('강의');g.evaluate('ed.blur()');g.wait_for_timeout(150);print('입력 뒤 좌우·상하 유지',g.evaluate('[gWeek.scrollLeft,gWeek.previousElementSibling.scrollLeft]'),g.evaluate('scrollY')-y,q.inner_text());g.tap('#v-week [data-again]');g.wait_for_timeout(100);print('반복',g.inner_text('#gWeek td[data-r="31"][data-c="4"]'),g.evaluate('gWeek.scrollLeft'),g.evaluate('scrollY')-y);g.screenshot(path=OUT+'s1.png')
    g.evaluate('scrollTo(0,0);gWeek.scrollLeft=0');g.tap('#wToday');g.wait_for_timeout(900);print('이번 주: 오늘 칸',g.evaluate("(()=>{const r=document.querySelector('#gWeek .nowr').getBoundingClientRect();return[Math.round(r.left),Math.round(r.right),Math.round(r.top)]})()"));g.screenshot(path=OUT+'s2.png')
    # 손가락으로 세로로 밀기: 표 위에서도 페이지가 움직임
    c=g.context.new_cdp_session(g)
    def swipe(x,y,dx,dy):
        c.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=x,y=y)]))
        for k in range(1,11):c.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=[dict(x=x+dx*k/10,y=y+dy*k/10)]));g.wait_for_timeout(16)
        c.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]));g.wait_for_timeout(600)
    P='[Math.round(scrollY),gWeek.scrollTop,Math.round(gWeek.scrollLeft),Math.round(gWeek.previousElementSibling.scrollLeft)]'
    g.evaluate('scrollTo(0,800);gWeek.scrollLeft=0');g.wait_for_timeout(100);print('시작',g.evaluate(P));swipe(220,500,0,-200);print('세로 밀기',g.evaluate(P));swipe(300,400,-150,0);print('가로 밀기',g.evaluate(P))
    g.evaluate('gWeek.scrollLeft=9999');g.screenshot(path=OUT+'s2.png');g.tap('#wMode [data-m=day]');g.evaluate("document.querySelector('#gWeek').scrollIntoView()")
    print('목표대로 보임(하루)',g.is_visible('.ghead [data-copy]'));g.tap('.ghead [data-copy]');g.wait_for_timeout(100);print('목표대로',g.inner_text('#toast'))
    print('ERR',errs);b.close()
