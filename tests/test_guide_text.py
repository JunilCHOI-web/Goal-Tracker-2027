import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
import http.server,threading,route
from playwright.sync_api import sync_playwright
H=open(INDEX).read()
class Q(http.server.BaseHTTPRequestHandler):
    def do_GET(s): s.send_response(200);s.send_header('content-type','text/html; charset=utf-8');s.end_headers();s.wfile.write(H.encode())
    def log_message(s,*a): pass
v=http.server.ThreadingHTTPServer(('127.0.0.1',8516),Q);threading.Thread(target=v.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CHROME);errs=[]
    for n,k in dict(pc=dict(viewport=dict(width=1400,height=900)),tab=dict(viewport=dict(width=820,height=1180),has_touch=True,is_mobile=True),ph=dict(viewport=dict(width=390,height=800),has_touch=True,is_mobile=True,color_scheme='dark')).items():
        c=b.new_context(device_scale_factor=1,**k);route.font(c);c.route('https://www.gstatic.com/**',lambda q:q.abort())
        g=c.new_page();g.on('pageerror',lambda x:errs.append(str(x)));g.goto('http://localhost:8516/');g.wait_for_timeout(700)
        g.screenshot(path=OUT+f'g_{n}_0.png');g.click('#guideBtn');g.click('#gMode');g.wait_for_timeout(200)
        for t in ['start','month','week','diary','stats','set']:
            g.click(f'[data-g={t}]');vis=g.eval_on_selector_all('#guideB>div','e=>e.filter(x=>!x.hidden).map(x=>x.id)');o=g.evaluate("[document.querySelector('#guideB').scrollWidth-document.querySelector('#guideB').clientWidth,document.querySelector('#guideB').scrollTop]")
            print(n,t,vis,o);g.wait_for_timeout(100);g.screenshot(path=OUT+f'g_{n}_{t}.png')
        g.keyboard.press('Escape');e=g.evaluate("document.querySelector('#guide').open");g.click('#guideBtn');g.click('#guideX');x=g.evaluate("document.querySelector('#guide').open");g.click('#guideBtn');g.mouse.click(3,3);y=g.evaluate("document.querySelector('#guide').open")
        print('closed by esc/btn/backdrop',not e,not x,not y,'hscroll',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
        if n=='pc':
            # 입력 중 열어도 내용 보존
            g.locator('#gWeek td[data-r="5"][data-c="0"]').click();g.keyboard.type('독서');g.click('#guideBtn');g.keyboard.press('Delete');g.keyboard.press('Escape');print('kept',g.inner_text('#gWeek td[data-r="5"][data-c="0"]'))
            # 설명에 나온 버튼 이름이 실제 화면에 있는지
            labels=set(g.eval_on_selector_all('#guide .k','e=>e.map(x=>x.textContent)'));real=set()
            g.evaluate("location.hash='month'");g.wait_for_timeout(200);g.fill('#f1t','임장');g.fill('#f1n','4')
            for h in ['month','week','diary','stats','template','keywords']:
                g.evaluate(f"location.hash='{h}'");g.wait_for_timeout(250);real|=set(g.eval_on_selector_all('main button,main label','e=>e.map(x=>x.textContent.trim())'))
            print('missing labels',labels-real);print('ver',g.inner_text('#ver'))
    print('errors',errs);b.close()
