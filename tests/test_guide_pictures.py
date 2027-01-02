import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
import layout as m1,route
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);er=[]
    for n,k in dict(pc=dict(viewport=dict(width=1200,height=800)),s=dict(viewport=dict(width=360,height=640),has_touch=True,is_mobile=True),d=dict(viewport=dict(width=390,height=844),has_touch=True,is_mobile=True,color_scheme='dark'),t=dict(viewport=dict(width=820,height=1180),has_touch=True,is_mobile=True),land=dict(viewport=dict(width=740,height=360),has_touch=True,is_mobile=True)).items():
        c=b.new_context(**k);route.font(c);c.route('https://www.gstatic.com/**',lambda q:q.abort());g=c.new_page();g.on('pageerror',lambda x:er.append(str(x)));g.goto('http://localhost:8517/');g.wait_for_timeout(600);g.click('#guideBtn');I=[]
        for i in range(16):
            g.wait_for_timeout(2300 if n in('pc','s','d') else 900);cur=g.evaluate("[gTrk.querySelector('.on')&&[...gTrk.children].findIndex(x=>x.classList.contains('on')),gNext.textContent,getComputedStyle(gPrev).visibility,guide.scrollHeight-guide.clientHeight,gPics.scrollHeight-gPics.clientHeight,Math.max(...[...gTrk.children[%d].querySelectorAll('.pc')].map(x=>Math.max(x.scrollHeight-x.clientHeight,x.firstChild.getBoundingClientRect().height-x.clientHeight)))]"%i)
            print(n,cur);g.screenshot(path=OUT+'x.png');im=Image.open(OUT+'x.png').convert('RGB');r=g.evaluate("(()=>{const r=guide.getBoundingClientRect();return[r.left,r.top,r.right,r.bottom]})()");I.append(im.crop([int(v) for v in r]))
            if i<15:g.click('#gNext')
        g.click('#gNext');print('closed',not g.evaluate('guide.open'))
        g.click('#guideBtn');g.keyboard.press('ArrowRight');g.wait_for_timeout(600);g.click('#gMode');v=g.is_visible('#g-start');g.click('#gMode');g.wait_for_timeout(300);print('key+mode',v,g.evaluate("gTrk.scrollLeft/gTrk.clientWidth"))
        w,h=I[0].size;q=5 if n!='land' else 3;R=Image.new('RGB',((w+8)*q,(h+8)*(-(-16//q))),'#888')
        for i,x in enumerate(I):R.paste(x,((i%q)*(w+8),(i//q)*(h+8)))
        print(n,'toc',g.evaluate("[gToc.scrollWidth-gToc.clientWidth,gToc.options.length]"));R.save(OUT+f'gs_{n}.png')
    print('ERR',er);b.close()
