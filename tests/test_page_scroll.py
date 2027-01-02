import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from mock import *
import layout as m1,json
S="""(()=>{const x=document.querySelector('section:not([hidden]) .gridwrap .act'),b=x.getBoundingClientRect(),w=x.closest('.gridwrap'),h=w.previousElementSibling.getBoundingClientRect().bottom,c=document.elementFromPoint(b.left+b.width/2,b.top+b.height/2);return[Math.round(scrollY),b.top>=h-1&&b.bottom<=innerHeight+1&&x.contains(c),w.scrollHeight<=w.clientHeight&&getComputedStyle(w).overflowY=='hidden']})()"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);dev=mkdev(b)
    for w,h,t in((360,640,1),(390,844,1),(820,1180,1),(1180,820,1),(844,390,1),(1400,900,0),(1366,650,0)):
        for tab,g_ in(('week','gWeek'),('month','gMonth'),('template','gTpl')):
            g=dev(viewport=dict(width=w,height=h),has_touch=bool(t),is_mobile=bool(t));g.evaluate(f"location.hash='{tab}'");g.wait_for_timeout(200)
            c=g.locator(f'#{g_} td[data-r="0"][data-c="0"]');c.scroll_into_view_if_needed();g.evaluate("scrollBy(0,120)");(c.tap() if t else c.click());n=g.locator(f'#{g_} td[data-c="0"]').count()
            g.evaluate(f"document.querySelector('#v-{tab} [data-chip=\"강의\"]').click()");R=[g.evaluate(S)]
            for i in range(n-2):g.evaluate(f"document.querySelector('#v-{tab} [data-again]').click()");R.append(g.evaluate(S))
            bar=g.evaluate(f"(()=>{{const q=document.querySelector('#v-{tab} [data-again]').getBoundingClientRect(),o=document.querySelector('#v-{tab} .bar');return[Math.round(q.top),o.offsetHeight,Math.round(document.querySelector('#{g_}').previousElementSibling.getBoundingClientRect().bottom)]}})()")
            print(w,h,tab,'항상 보임',all(r[1] for r in R),'안쪽 스크롤 없음',all(r[2] for r in R),'한 번에 최대',max(abs(a[0]-b_[0]) for a,b_ in zip(R,R[1:])),'반복 버튼/버튼 줄/머리 끝',bar)
            if t and tab=='week' and w==360:g.screenshot(path=OUT+'s1.png')
            if not t:
                g.evaluate('scrollTo(0,0)');c.click();K=[]
                for k in['ArrowDown']*(n-1)+['ArrowUp']*(n-1)+['ArrowRight']*6:g.keyboard.press(k);K.append(g.evaluate(S))
                print('   방향키',all(r[1] for r in K),max(abs(a[0]-b_[0]) for a,b_ in zip(K,K[1:])))
                if tab=='week':
                    g.evaluate("scrollTo(0,0)");a=g.locator('#gWeek td[data-r="4"][data-c="1"]').bounding_box();g.mouse.move(a['x']+5,a['y']+5);g.mouse.down()
                    for y in range(int(a['y']),h-4,7):g.mouse.move(a['x']+6,y)
                    for i in range(80):g.mouse.move(a['x']+6+i%2*3,h-5-i%3)
                    g.mouse.up();print('   끌어서 선택',g.evaluate("gWeek.querySelectorAll('.sel').length"),g.evaluate('scrollY'))
            g.context.close()
    # 휴대폰: 7일 보기 입력, 새로 그려도 위치 유지, 이번 주, 돌리기
    g=dev(viewport=dict(width=360,height=640),has_touch=True,is_mobile=True);g.tap('#wMode [data-m=p]');g.evaluate("document.querySelector('#gWeek td[data-r=\"30\"][data-c=\"3\"]').scrollIntoView({block:'center'})");y=g.evaluate('scrollY')
    for cc in(0,3,6):
        q=g.locator(f'#gWeek td[data-r="30"][data-c="{cc}"]');q.tap();q.tap();g.keyboard.type('전화임장 시세');g.wait_for_timeout(100);print('입력칸',cc,g.evaluate("(()=>{const r=ed.getBoundingClientRect();return[Math.round(r.left),Math.round(r.right),Math.round(r.height),getComputedStyle(ed).fontSize,document.activeElement==ed]})()"),'이동',g.evaluate('scrollY')-y)
        if cc==6:g.screenshot(path=OUT+'s2.png')
        g.keyboard.press('Tab') if cc==0 else g.evaluate('ed.blur()')
    print('저장',g.inner_text('#gWeek td[data-r="30"][data-c="6"]'),'위치 유지',g.evaluate('scrollY')-y)
    g.evaluate('scrollTo(0,0)');g.tap('#wToday');g.wait_for_timeout(900);print('이번 주',g.evaluate("(()=>{const r=document.querySelector('#gWeek .nowr').getBoundingClientRect();return[Math.round(r.top),innerHeight,scrollY]})()"));g.screenshot(path=OUT+'s3.png')
    for m in(['week','p'],['week','day'],['month','p'],['template','']):
        g.evaluate(f"location.hash='{m[0]}'");g.wait_for_timeout(150)
        if m[1]:g.evaluate(f"document.querySelector('#v-{m[0]} .seg [data-m={m[1]}]').click()")
        print(m,g.evaluate(m1.CHK))
    print('ERR',errs);b.close()
