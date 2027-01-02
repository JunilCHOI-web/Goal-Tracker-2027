import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from mock import *
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);dev=mkdev(b)
    st=lambda g:g.inner_text('#status');cell=lambda g,r,c:g.locator(f'#gWeek td[data-r="{r}"][data-c="{c}"]')
    def put(g,r,c,t): cell(g,r,c).click();g.keyboard.type(t);g.keyboard.press('Enter')
    O=dev(viewport=dict(width=1400,height=900));login(O,'OWNER',OWN);print('owner, old rules:',st(O),O.evaluate("document.querySelector('#joinD').open"))
    put(O,5,0,'독서');O.wait_for_timeout(1500);O.goto(U+'#admin');O.wait_for_timeout(300);print('invite box',O.is_visible('#invBox'),O.inner_text('#invCode'));O.click('#invNew');code=O.inner_text('#invCode');O.click('#invRules');O.wait_for_timeout(200);r=O.evaluate('navigator.clipboard.readText()');print(len(code),OWN in r,code.replace('-','') in r);open(OUT+'rules.txt','w').write(r)
    O.click('#invMsg');O.wait_for_timeout(200);print(O.evaluate('navigator.clipboard.readText()').replace(code,'****-****'))
    A=dev(viewport=dict(width=1400,height=900));login(A,'A','a@example.com');print('member before rules:',st(A));A.fill('#joinC',code);A.click('#joinGo');A.wait_for_timeout(200);print(A.inner_text('#joinE'))
    RULE.update(mode='v3',code=code.replace('-',''))
    O.reload();O.wait_for_timeout(900);print('owner, new rules:',st(O),O.is_visible('#invBox'))
    A.fill('#joinC','WRONG123');A.click('#joinGo');A.wait_for_timeout(200);print('wrong:',A.inner_text('#joinE'));A.fill('#joinC',code.lower());A.screenshot(path=OUT+'j.png');A.click('#joinGo');A.wait_for_timeout(700);print('joined:',st(A),A.evaluate("document.querySelector('#joinD').open"))
    put(A,5,1,'전화임장');A.wait_for_timeout(1500);print('A saved',DB.get('users/A/goal2027/w20261227'),'| A sees owner cell:',repr(cell(A,5,0).inner_text()));A.goto(U+'#keywords');A.wait_for_timeout(500);print('A invite box',A.is_visible('#invBox'));A.goto(U+'#week')
    # new code: existing member stays, old code stops working
    RULE['code']='NEWCODE2';A.reload();A.wait_for_timeout(700);print('A after code change:',st(A));B=dev(viewport=dict(width=390,height=800));login(B,'B','b@example.com');B.fill('#joinC',code);B.click('#joinGo');B.wait_for_timeout(200);print('B old code:',B.inner_text('#joinE'));B.click('#joinX');print('B later:',st(B),B.is_visible('#join'),B.evaluate('document.documentElement.scrollWidth'))
    # member removed by owner
    del DB['members/A'];A.wait_for_timeout(700);print('A removed:',st(A))
    # shared browser: A's unsent text must not go to C
    DB['members/C']={'code':'x','at':'now'};A.click('#joinX');put(A,6,1,'비밀메모');A.wait_for_timeout(400);A.click('#logout');A.wait_for_timeout(300);login(A,'C','c@example.com');A.wait_for_timeout(1500);print('C:',st(A),repr(cell(A,6,1).inner_text()),repr(cell(A,5,1).inner_text()),[k for k in DB if '/C/' in k])
    DB['members/A']={'code':'x','at':'now'};A.click('#logout');A.wait_for_timeout(300);login(A,'A','a@example.com');A.wait_for_timeout(1500);print('A back:',st(A),cell(A,5,1).inner_text(),cell(A,6,1).inner_text())
    print('ERR',errs);b.close()
