import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from mock import *
import layout as m1
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);dev=mkdev(b);RULE.update(mode='v3',code='X')
    cell=lambda g,r,c:g.locator(f'#gWeek td[data-r="{r}"][data-c="{c}"]');st=lambda g,r,c:(cell(g,r,c).inner_text(),(cell(g,r,c).get_attribute('class') or '').replace('act','').strip())
    ts=lambda g:g.evaluate("document.querySelector('#toast')?.innerText||[...document.querySelectorAll('[role=status]')].map(x=>x.innerText).join('|')")
    P=dev(viewport=dict(width=1400,height=900));B='#v-week [data-clear]'
    def put(r,t):cell(P,r,0).click();P.keyboard.type(t);P.keyboard.press('Enter')
    put(8,'강이');P.click('#v-week [data-cat=share]');print('오타 분류',st(P,8,0));P.click(B);P.wait_for_timeout(100);print('바로 지우기',st(P,8,0),ts(P))
    P.click('#v-week [data-cat=inv]');cell(P,8,0).click();P.click(B);print('칸 골라 지우기',st(P,8,0));P.click('#v-week [data-act=undo]');print('되돌리기',st(P,8,0));cell(P,8,0).click();P.keyboard.press('Control+y')
    P.click(B);P.wait_for_timeout(100);print('분류 없는 칸',st(P,8,0),ts(P))
    cell(P,20,3).click();P.click(B);P.wait_for_timeout(100);print('빈 칸',ts(P))
    put(9,'독서모임');put(10,'독서');cell(P,9,0).click();P.click(B);P.wait_for_timeout(100);print('독서모임',st(P,9,0),ts(P));P.click('#v-week [data-act=undo]')
    put(11,'임장보고서');put(12,'임장');cell(P,11,0).click();P.click(B);P.wait_for_timeout(100);print('임장보고서',st(P,11,0),st(P,12,0),ts(P));P.click('#v-week [data-act=undo]');print('되돌림',st(P,11,0),st(P,12,0))
    cell(P,13,0).click();P.keyboard.type('일');P.click(B);P.wait_for_timeout(100);print('일(입력 중)',st(P,13,0),ts(P));P.click('#v-week [data-act=undo]');print(st(P,13,0))
    cell(P,9,0).click();cell(P,12,0).click(modifiers=['Shift']);P.click(B);P.wait_for_timeout(100);print('여러 칸',[st(P,r,0) for r in range(9,13)],ts(P));P.click('#v-week [data-act=undo]');print('한 번에 되돌림',[st(P,r,0)[1] for r in range(9,13)])
    cell(P,12,0).click();P.keyboard.press('Delete');print('Delete',st(P,12,0));put(12,'스트레칭');print(st(P,12,0));cell(P,12,0).click();P.screenshot(path=OUT+'c_pc.png')
    for w,cs in((360,'light'),(390,'dark')):
        g=dev(viewport=dict(width=w,height=780),has_touch=True,is_mobile=True,color_scheme=cs);login(g,'O%d'%w,OWN,'최운영');g.wait_for_timeout(300)
        cell(g,12,0).tap();cell(g,12,0).tap();g.keyboard.type('강이');g.tap('#v-week [data-cat=inv]');a=st(g,12,0);g.tap(B);print(w,a,st(g,12,0))
        cell(g,12,0).tap();cell(g,12,0).tap();g.keyboard.press('Control+a');g.keyboard.press('Backspace');g.keyboard.press('Enter');print('글 비우기',st(g,12,0))
        for t in('week','month'):
            g.evaluate(f"location.hash='{t}'");g.wait_for_timeout(3500 if t=='week' else 300);print(w,t,*g.evaluate(m1.CHK),g.evaluate(f"[...document.querySelectorAll('#v-{t} .cbar button')].map(b=>[Math.round(b.offsetWidth),b.scrollWidth>b.clientWidth])"))
            g.evaluate(f"document.querySelector('#v-{t} .cbar').scrollIntoView({{block:'center'}})");g.screenshot(path=OUT+f'c{w}_{t}.png')
    g.tap('#guideBtn') if g.is_visible('#guideBtn') else None
    print('ERR',errs);b.close()
