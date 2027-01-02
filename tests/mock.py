import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from route import INDEX,OUT,CHROME
import json,http.server,threading,time,sys
from playwright.sync_api import sync_playwright
import route
class Q(http.server.BaseHTTPRequestHandler):
    def do_GET(s): s.send_response(200);s.send_header('content-type','text/html; charset=utf-8');s.end_headers();s.wfile.write(open(INDEX,'rb').read())
    def log_message(s,*a): pass
_v=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=_v.serve_forever,daemon=True).start()
U=f'http://localhost:{_v.server_port}/Goal-Tracker-2027/'
OWN='owner@example.com';DB={};RULE={'mode':'old','code':None};LOG=[]
def ismem(u): return u['email']==OWN or 'members/'+u['uid'] in DB
def allow(u,op,path,data=None,after=None,w=None):
    if not u: return False
    p=path.split('/');own=u['email']==OWN;m=RULE['mode']
    if p[0]=='users':
        if p[1]!=u['uid']: return False
        return own if m=='old' else ismem(u)
    if m=='old': return False
    if p[0]=='members':
        if op in('get','list') and own and m in('v3','v4'): return True
        return p[1]==u['uid'] and (op=='get' or (op=='create' and set(data)=={'code','at'} and data['code']==RULE['code']))
    if m not in('v3','v4'): return False
    if p[0]=='profiles':
        if op in('get','list'): return own
        return op in('create','update') and p[1]==u['uid'] and ismem(u) and set(after)<={'name','email','last','ver','docs','bytes','u','m'} and after['email']==u['email'] and isinstance(after['name'],str) and data.get('last')=={'__now':1}
    if p[0]=='feedback' and m=='v4':
        par=DB.get('/'.join(p[:2])) or {};mine=par.get('uid')==u['uid'];NOW={'__now':1}
        if len(p)>2:
            if op in('get','list'): return own or mine
            if op=='delete': return own
            return op=='create' and set(data)=={'own','text','at'} and 0<len(data['text'])<=1000 and data['at']==NOW and ((own and data['own'] is True) or (ismem(u) and data['own'] is False and mine))
        if op=='list': return own or w==['uid','==',u['uid']]
        if op=='get': return own or mine
        if op=='update':
            k=set(data)
            if own and k<={'done','rBy','rAt','n'}: return True
            return ismem(u) and mine and ((k=={'uSeen'} and data['uSeen']==NOW) or (k<={'done','rBy','rAt','n'} and after['rBy']=='u' and data.get('rAt')==NOW and after['done'] is False))
    if p[0]=='feedback':
        if op in('get','list','delete'): return own
        if op=='create': return ismem(u) and set(data)<={'uid','name','email','text','where','at','done'} and data['uid']==u['uid'] and data['email']==u['email'] and 0<len(data['text'])<=1000 and data['done'] is False and data['at']=={'__now':1} and len(data['where'])<=100
        return own and set(data)=={'done'}
    return False
def mix(a,b):
    a=dict(a or {})
    for k,x in b.items():
        if isinstance(x,dict):
            if '__del' in x: a.pop(k,None)
            elif '__inc' in x: a[k]=(a.get(k) or 0)+x['__inc']
            elif '__now' in x: a[k]=int(time.time()*1000)
            else: a[k]=mix(a.get(k),x)
        else: a[k]=x
    return a
def rpc(q):
    q=json.loads(q);u,op,path=q['u'],q['op'],q['path'];LOG.append((op,path))
    if op=='list':
        w=q.get('where')
        if not allow(u,'list',path+'/x',w=w): return 'DENY'
        n=path.count('/')+1
        return json.dumps({k.split('/')[-1]:x for k,x in DB.items() if k.startswith(path+'/') and k.count('/')==n and (not w or x.get(w[0])==w[2])})
    if op=='get': return json.dumps(DB.get(path)) if allow(u,'get',path) else 'DENY'
    if op=='delete':
        if not allow(u,'delete',path): return 'DENY'
        DB.pop(path,None);return 'null'
    d=q['data'];new=mix(DB.get(path) if q.get('merge') else {},d)
    if not allow(u,'create' if path not in DB else 'update',path,d,new): return 'DENY'
    DB[path]=new;return 'null'
M='''let user=JSON.parse(localStorage.__u||'null'),acb;const C=async(op,path,x={})=>{const r=await __rpc(JSON.stringify({u:user,op,path,...x}));if(r=='DENY')throw{code:'permission-denied'};return JSON.parse(r)};
export const initializeApp=()=>{},getAuth=()=>({}),onAuthStateChanged=(a,f)=>{acb=f;setTimeout(()=>f(user),30)};export class GoogleAuthProvider{setCustomParameters(){}}
export const signInWithPopup=async()=>{user=window.__next;localStorage.__u=JSON.stringify(user);acb(user)},signOut=async()=>{user=null;localStorage.__u='null';acb(null)};
export const getFirestore=()=>({}),collection=(d,...p)=>[...(typeof d=='string'?[d]:[]),...p].join('/'),doc=(c,...i)=>[...(typeof c=='string'?[c]:[]),...(i.length?i:['r'+Math.random().toString(36).slice(2)])].join('/'),query=(c,w)=>({c,w}),where=(...w)=>w,deleteField=()=>({__del:1}),serverTimestamp=()=>({__now:1}),increment=n=>({__inc:n});
export const getDoc=async p=>{const j=await C('get',p);return{exists:()=>!!j}},setDoc=async(p,data,o)=>{await C('set',p,{data,merge:!!o?.merge});await window.__poll?.()};
export const writeBatch=()=>{const o=[];return{set:(p,data)=>o.push(['set',p,{data}]),update:(p,data)=>o.push(['set',p,{data,merge:true}]),delete:p=>o.push(['delete',p]),commit:async()=>{for(const x of o)await C(...x)}}};export const getDocs=async c=>{const p=c.c||c,m=await C('list',p,{where:c.w});return{docs:Object.entries(m).map(([id,d])=>({id,ref:p+'/'+id,data:()=>d}))}},addDoc=(c,data)=>C('set',c+'/f'+Math.random().toString(36).slice(2),{data}),updateDoc=(p,data)=>C('set',p,{data,merge:true}),deleteDoc=p=>C('delete',p);
export const onSnapshot=(c,o,n,e)=>{let last,stop,pm={};const poll=window.__poll=async()=>{if(stop)return;let m;try{m=await C('list',c)}catch(x){stop=1;clearInterval(t);return e(x)}const j=JSON.stringify(m);if(j===last)return;last=j;const mk=([id,d])=>({id,data:()=>d}),ch=Object.entries(m).filter(([i,d])=>JSON.stringify(d)!=JSON.stringify(pm[i])).map(x=>({type:'modified',doc:mk(x)}));pm=m;n({metadata:{fromCache:false},docs:Object.entries(m).map(mk),docChanges:()=>ch})};const t=setInterval(poll,200);poll();return()=>{stop=1;clearInterval(t)}};'''
errs=[]
def mkdev(b,noguide=True):
    def dev(**k):
        c=b.new_context(permissions=['clipboard-read','clipboard-write'],**k);route.font(c);c.expose_function('__rpc',rpc)
        c.route('https://www.gstatic.com/**',lambda q:q.fulfill(body=M if q.request.url.endswith('/m.js') else "export * from 'https://www.gstatic.com/m.js'",content_type='text/javascript',headers={'access-control-allow-origin':'*'}))
        g=c.new_page()
        if noguide: g.add_init_script("addEventListener('DOMContentLoaded',()=>{document.querySelector('#guide').showModal=()=>{}})")
        g.on('pageerror',lambda x:errs.append(str(x)));g.goto(U);g.wait_for_timeout(400);return g
    return dev
def login(g,uid,mail,name=None):
    g.evaluate("u=>{window.__next=u}",{'uid':uid,'email':mail,'displayName':name});g.click('#login');g.wait_for_timeout(500)
