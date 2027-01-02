import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from mock import *
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);dev=mkdev(b,False);RULE.update(mode='v3',code='ABCD2345')
    g=dev(viewport=dict(width=360,height=640),has_touch=True,is_mobile=True);login(g,'M1','m1@example.com');g.fill('#joinC','abcd-2345');g.tap('#joinGo');g.wait_for_timeout(900)
    print('가입 뒤 자동 열림',g.evaluate("guide.open"),g.inner_text('#guideT'))
    on=lambda:g.evaluate("[[...gTrk.children].findIndex(x=>x.classList.contains('on')),+gToc.value,Math.round(gTrk.scrollLeft/gTrk.clientWidth)]")
    I=[]
    for v in('3','5','6'):
        g.select_option('#gToc',v);g.wait_for_timeout(400);print('목차',v,on())
        if v in('3','5','6'):g.wait_for_timeout(1800)
        g.wait_for_timeout(150 if v!='13' else 1800);g.screenshot(path=OUT+'x.png');I.append(Image.open(OUT+'x.png').convert('RGB'))
    g.tap('#gPrev');g.wait_for_timeout(700);print('이전',on());g.tap('#gNext');g.wait_for_timeout(700);print('다음',on())
    g.select_option('#gToc','4');g.wait_for_timeout(450);g.screenshot(path=OUT+'x.png');I.append(Image.open(OUT+'x.png').convert('RGB'))
    g.tap('#gMode');print(g.inner_text('#guideT'));g.tap('#gMode');g.wait_for_timeout(300);print(g.inner_text('#guideT'),on());g.tap('#guideX');g.tap('#guideBtn');g.wait_for_timeout(300);print('다시 열기',on())
    # 그림 속 색이 실제 분류와 같은지
    print('색 불일치',g.evaluate("""[...document.querySelectorAll('.mk i[class*=c-]')].filter(i=>i.textContent.trim()&&!i.querySelector('i')).map(i=>[i.textContent.replace(/×/,'').trim(),i.className.match(/c-(\\w+)/)[1]]).filter(([t,c])=>!['투자','나눔','업무','건강','관계','기타','재능기부'].includes(t)&&classify(t).cat!=c)"""))
    print('ERR',errs);b.close()
    c=Image.new('RGB',(370*len(I),640),'#888');[c.paste(x,(i*370,0)) for i,x in enumerate(I)];c.save(OUT+'a.png')
