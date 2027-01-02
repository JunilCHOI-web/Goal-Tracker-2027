import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from mock import *
import layout as m1
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);dev=mkdev(b);RULE.update(mode='v3',code='X');I=[]
    J="(()=>{const q=s=>document.querySelector(s).getBoundingClientRect(),t=x=>[Math.round(x.left),Math.round(x.top),Math.round(x.right),Math.round(x.bottom)];return{brand:t(q('.brand')),h1:t(q('h1')),guide:t(q('#guideBtn')),out:t(q('#logout')),head:Math.round(q('header').height),by:t(q('.by')),W:innerWidth}})()"
    for w,h,cs in((320,640,'light'),(360,740,'light'),(390,800,'dark'),(820,1100,'light'),(1024,768,'dark'),(1400,800,'light')):
        ph=w<700;g=dev(viewport=dict(width=w,height=h),has_touch=w<1100,is_mobile=w<1100,color_scheme=cs);g.screenshot(path=OUT+'y.png');I.append(Image.open(OUT+'y.png').convert('RGB').crop((0,0,w,170)));print(w,'전',g.evaluate("[document.querySelector('header').offsetHeight,Math.round(document.querySelector('#login').getBoundingClientRect().top)]"))
        login(g,'O%d'%w,OWN,'최운영');g.wait_for_timeout(400)
        for t in('week','keywords','admin'):
            g.evaluate(f"location.hash='{t}'");g.wait_for_timeout(300);r=g.evaluate(m1.CHK);print(w,t,r,g.evaluate(J) if t=='week' else '')
            if t=='week':
                g.evaluate('scrollTo(0,0)');g.screenshot(path=OUT+'x.png');I.append(Image.open(OUT+'x.png').convert('RGB').crop((0,0,w,260)))
                g.evaluate('scrollTo(0,1e6)');g.wait_for_timeout(100);g.screenshot(path=OUT+'x.png');I.append(Image.open(OUT+'x.png').convert('RGB').crop((0,h-260,w,h)))
    print('ERR',errs);b.close()
    W=2100;c=Image.new('RGB',(W,1700),'#888');x=y=0
    for i in I:
        if x+i.width>W:x=0;y+=270
        c.paste(i,(x,y));x+=i.width+10
    c.crop((0,0,W,y+270)).save(OUT+'b.png')
