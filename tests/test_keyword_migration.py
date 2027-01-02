import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
from mock import *
KI='투자|강의|운동|스트레칭|독서';KH='건강|수면|식사'
C={'새 사람':{},'운동만 옮겨진 새 사람':{'kwv':'1'},'투자만 고침':{'kw_inv':KI},'둘 다 고침':{'kw_inv':KI,'kw_health':KH},'건강만 고침':{'kw_health':KH},
 'v1 투자 고침':{'kw_inv':'투자|강의|스트레칭','kwv':'1'},'v1 둘 다':{'kw_inv':'투자|스트레칭','kw_health':KH+'|운동','kwv':'1'},'v1 건강만':{'kw_health':KH+'|운동','kwv':'1'},'v1 운동을 다시 투자로':{'kw_inv':'투자|운동|스트레칭','kw_health':KH,'kwv':'1'},
 '둘 다 뺌':{'kw_inv':'투자|강의'},'스트레칭만 나눔':{'kw_inv':'투자|강의|운동','kw_share':'나눔|스트레칭'},'v2 다시 투자로':{'kw_inv':KI,'kw_health':KH,'kwv':'2'}}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);dev=mkdev(b);RULE.update(mode='v3',code='ABCD2345')
    for i,(n,c) in enumerate(C.items()):
        u=f'K{i}';DB['members/'+u]={'code':'x','at':1};DB[f'users/{u}/goal2027/w20261227']={'v':{'a20261227s10':'운동','a20261227s11':'강의'}}
        if c:DB[f'users/{u}/goal2027/cfg']={'v':dict(c)}
        g=dev(viewport=dict(width=1200,height=800));login(g,u,u+'@example.com');g.wait_for_timeout(1300)
        g.evaluate("location.hash='keywords'");g.wait_for_timeout(250)
        r=(g.evaluate("[classify('운동').cat,classify('스트레칭').cat]"),g.evaluate("[...document.querySelectorAll('#kwList [data-del=\"운동\"]')].map(x=>x.dataset.c)"),g.inner_text('#status'));d=DB.get(f'users/{u}/goal2027/cfg',{}).get('v')
        g.evaluate("location.hash='week'");g.wait_for_timeout(200);g.keyboard.press('Control+z');g.wait_for_timeout(200);r+=('되돌리기 뒤',g.evaluate("classify('스트레칭').cat"))
        k=len(LOG);g.reload();g.wait_for_timeout(1500);w=[x for x in LOG[k:] if x[0]=='set' and 'goal2027' in x[1]];print(n,r,d,'재접속 쓰기',len(w),g.evaluate("classify('운동').cat"))
    g=dev(viewport=dict(width=1200,height=800));print('로그인 전',g.evaluate("classify('운동').cat"));g.evaluate("location.hash='keywords'");g.wait_for_timeout(200)
    # 옛 백업 불러오기
    import json;u='K0';g=dev(viewport=dict(width=1200,height=800));login(g,u,u+'@example.com');g.wait_for_timeout(1200);g.evaluate("location.hash='keywords'")
    g.set_input_files('#bkFile',dict(name='b.json',mimeType='application/json',buffer=json.dumps(dict(app='goal2027-v1',docs=dict(cfg=dict(kw_inv=KI,kw_health=KH)))).encode()));g.wait_for_timeout(1500);print('옛 백업 뒤',g.evaluate("classify('운동').cat"),DB['users/K0/goal2027/cfg']['v'])
    print('ERR',errs);b.close()
