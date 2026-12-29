import json,re,subprocess,html,os
S='/tmp/claude-0/-home-user-rk/1a7aca1f-30ff-5372-a445-31aab957da4a/scratchpad/tax'
B='https://ilhealthagents.com/wp-json/wp/v2'
def apply(pid,reps,title=None,meta=None,show=r'2026',dry=False):
    d=json.load(open('%s/q%d.json'%(S,pid))); c=d['content']['raw']; n=c
    for r in reps:
        old,new=r[0],r[1]; cnt=r[2] if len(r)>2 else 1
        rx=re.compile(re.escape(old).replace('\\ ','\\s+')); k=len(rx.findall(n))
        assert (k==cnt if cnt else k>=1),(pid,old[:70],k)
        n=rx.sub(lambda m,new=new: new,n)
    assert '\u2014' not in n.replace(c,'') or True
    for a,b in zip(re.findall(r'<(table|ul|ol|tr|td|p)\b',c),[0]): pass
    for t in ('table','tr','td','th','ul','ol','li','p','h2','h3'):
        assert len(re.findall(r'<%s\b'%t,n))-len(re.findall(r'</%s>'%t,n))==len(re.findall(r'<%s\b'%t,c))-len(re.findall(r'</%s>'%t,c)),(pid,t)
    body={'content':n}
    if title: body['title']=title
    if meta:
        for k,v in meta.items():
            if k=='_yoast_wpseo_metadesc': assert 150<=len(v)<=160,(pid,len(v),v)
            if k=='_yoast_wpseo_title': assert len(v)<=60,(pid,len(v))
        body['meta']=meta
    new_dash=[x for x in re.findall(r'[\u2013\u2014]',n)]; old_dash=re.findall(r'[\u2013\u2014]',c)
    assert len(new_dash)<=len(old_dash),(pid,'dash added')
    left=[re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',n[max(0,m.start()-70):m.start()+70])) for m in re.finditer(show,n)]
    print('== %d: %d chars -> %d; remaining /%s/: %d'%(pid,len(c),len(n),show,len(left)))
    for l in left: print('     ~',l)
    if dry: return
    p='%s/out/%d.json'%(S,pid); json.dump(body,open(p,'w'))
    code=subprocess.run(['curl','-sS','-m','90','-o','/dev/null','-w','%{http_code}','-X','POST','-H','Content-Type: application/json','--data-binary','@'+p,'%s/posts/%d'%(B,pid)],capture_output=True,text=True).stdout
    a=json.loads(subprocess.run(['curl','-sS','-m','60','%s/posts/%d?context=edit&nc=%d'%(B,pid,os.getpid())],capture_output=True,text=True).stdout)
    ok=a['content']['raw']==n and (not title or a['title']['raw']==title) and all(a['meta'].get(k)==v for k,v in (meta or {}).items())
    print('   POST',code,'saved-intact' if ok else 'MISMATCH')
    if ok: json.dump(a,open('%s/q%d.json'%(S,pid),'w'))

def yearshift(c,protect,swaps,frm='2026',to='2027'):
    """protect: phrases kept verbatim; swaps: (old,new,count) applied before the year shift."""
    n=c
    for i,r in enumerate(swaps):
        old,new=r[0],r[1]; cnt=r[2] if len(r)>2 else 1
        rx=re.compile(re.escape(old).replace('\\ ','\\s+')); k=len(rx.findall(n))
        assert (k==cnt if cnt else k>=1),('swap',old[:80],k)
        n=rx.sub(lambda m,new=new: new.replace(frm,'\x00Y\x00').replace(to,'\x00Z\x00'),n)
    for i,p in enumerate(protect):
        assert p in n,('protect',p[:80])
        n=n.replace(p,p.replace(frm,'\x00Y\x00'))
    n=n.replace(frm,to).replace('\x00Y\x00',frm).replace('\x00Z\x00',to)
    return n
def review(c,n,pat=r'2027|2026'):
    import difflib
    a=re.split(r'(?<=[.:?!>])\s+',re.sub(r'<[^>]+>',' ',c)); b=re.split(r'(?<=[.:?!>])\s+',re.sub(r'<[^>]+>',' ',n))
    for l in difflib.unified_diff(a,b,lineterm='',n=0):
        if l[0] in '+' and not l.startswith('+++') and l[1:].strip(): print('   +',re.sub(r'\s+',' ',l[1:]).strip()[:330])
def save(pid,n,title=None,meta=None):
    d=json.load(open('%s/q%d.json'%(S,pid))); c=d['content']['raw']
    for t in ('table','tr','td','th','ul','ol','li','p','h2','h3'):
        assert len(re.findall(r'<%s\b'%t,n))-len(re.findall(r'</%s>'%t,n))==len(re.findall(r'<%s\b'%t,c))-len(re.findall(r'</%s>'%t,c)),(pid,t)
    assert len(re.findall(r'[\u2013\u2014]',n))<=len(re.findall(r'[\u2013\u2014]',c)),'dash'
    body={'content':n}
    if title: body['title']=title
    if meta:
        for k,v in meta.items():
            if k=='_yoast_wpseo_metadesc': assert 150<=len(v)<=160,(pid,len(v),v)
            if k=='_yoast_wpseo_title': assert len(v)<=60,(pid,len(v))
        body['meta']=meta
    p='%s/out/%d.json'%(S,pid); json.dump(body,open(p,'w'))
    code=subprocess.run(['curl','-sS','-m','90','-o','/dev/null','-w','%{http_code}','-X','POST','-H','Content-Type: application/json','--data-binary','@'+p,'%s/posts/%d'%(B,pid)],capture_output=True,text=True).stdout
    a=json.loads(subprocess.run(['curl','-sS','-m','60','%s/posts/%d?context=edit&nc=%d'%(B,pid,os.getpid())],capture_output=True,text=True).stdout)
    ok=a['content']['raw']==n and (not title or a['title']['raw']==title) and all(a['meta'].get(k)==v for k,v in (meta or {}).items())
    print('== %d POST %s %s'%(pid,code,'saved-intact' if ok else 'MISMATCH'))
    if ok: json.dump(a,open('%s/q%d.json'%(S,pid),'w'))
def raw(pid): return json.load(open('%s/q%d.json'%(S,pid)))['content']['raw']
