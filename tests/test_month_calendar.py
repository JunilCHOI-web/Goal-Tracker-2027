import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from mock import *
import layout as m1
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);dev=mkdev(b);RULE.update(mode='v3',code='X');I=[]
    P=dev(viewport=dict(width=1400,height=900));P.evaluate("location.hash='month'");P.wait_for_timeout(300)
    for m in range(1,13):
        P.select_option('#mSel',str(m));P.wait_for_timeout(60);h=P.evaluate("[...document.querySelectorAll('#gMonth tbody tr:nth-child(4n+1)')].map(t=>{const h=[...t.querySelectorAll('th.d')].slice(0,7);return[t.querySelector('.wk').innerText,h[0].innerText.trim(),h[6].innerText.trim(),h.filter(x=>x.style.opacity).length]})");print(m,h[0],h[-1],len(h))
    C=lambda r,c:P.locator(f'#gMonth td[data-r="{r}"][data-c="{c}"]')
    P.select_option('#mSel','2');C(0,1).click();P.keyboard.type('임장');P.keyboard.press('Enter');print('2월 첫 주에 적음',C(0,1).inner_text())
    P.select_option('#mSel','1');print('1월 같은 날',C(12,1).inner_text());P.evaluate("location.hash='week'");P.select_option('#wSel','4');P.wait_for_timeout(100);print('주간 5주',P.locator('#gWeek td[data-r="0"][data-c="1"]').inner_text())
    P.evaluate("location.hash='month'");P.select_option('#mSel','2');P.wait_for_timeout(200);P.screenshot(path=OUT+'c1.png');print(P.inner_text('#mSumP'))
    P.evaluate("()=>{window.__b=null;navigator.clipboard.write=async i=>{const x=await i[0].getType('image/png');window.__b=await new Promise(r=>{const f=new FileReader;f.onload=()=>r(f.result);f.readAsDataURL(x)})}}");P.click('[data-shot=mp]');P.wait_for_timeout(2500);u=P.evaluate('window.__b');import base64;open(OUT+'c2.png','wb').write(base64.b64decode(u.split(',')[1])) if u else print('복사 이미지 없음')
    for w,cs in((360,'light'),(390,'dark'),(820,'dark')):
        g=dev(viewport=dict(width=w,height=780),has_touch=True,is_mobile=True,color_scheme=cs)
        for t in('week','month'):
            g.evaluate(f"location.hash='{t}'");g.wait_for_timeout(300);print(w,t,*g.evaluate(m1.CHK));g.screenshot(path=OUT+f'x.png');I.append(Image.open(OUT+'x.png').convert('RGB').crop((0,0,w,330)))
    print('ERR',errs);b.close()
    a=Image.open(OUT+'c1.png').convert('RGB');z=Image.open(OUT+'c2.png').convert('RGB');z=z.resize((700,z.height*700//z.width))
    W=2130;c=Image.new('RGB',(W,1600),'#888');c.paste(a,(0,0));c.paste(z,(1410,0));x=0;y=910
    for i in I:
        if x+i.width>W:x=0;y+=340
        c.paste(i,(x,y));x+=i.width+10
    c.save(OUT+'b.png')
