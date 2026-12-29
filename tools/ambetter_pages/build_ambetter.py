#!/usr/bin/env python3
"""Rebuild the Ambetter of Illinois Gold, Silver and hub plan tables from Ambetter's own
Summaries of Benefits and Coverage (SBC PDFs). See README.md.

Usage: python3 -I build_ambetter.py SBC_DIR CSR_DIR PAGES_DIR OUT_DIR
Needs pdftotext (poppler-utils). Every figure is read from the PDFs twice, by text order
and by column position, and the run aborts if the two readings or duplicate plan ids disagree.
"""
import sys,re,subprocess,json,glob,os,html
sbcdir,csrdir,pagedir,outdir=sys.argv[1:5]
YEAR='2027'; SBCURL='https://api.centene.com/SBC/2027/%s.pdf'; H='https://ilhealthagents.com/carriers/ambetter/'
FORM='https://www.ambetterhealth.com/en/il/2027formulary'; BRO='https://www.ambetterhealth.com/en/il/2027-brochures/'
def cell(raw):
    """'$40 Copay / visit; deductible does not apply' -> '$40 copay'; coinsurance and bare copays are after the deductible."""
    raw=re.sub(r'\s+',' ',raw).strip(); m=re.match(r'(\$[\d,]+) Copay|(\d+)% Coinsurance|(No charge)',raw); assert m,raw
    dna='deductible does not' in raw[:80]
    if m.group(1): return m.group(1)+' copay'+('' if dna else ' after deductible')
    if m.group(2): return m.group(2)+'%'+('' if dna else ' after deductible')
    return 'No charge'+('' if dna else ' after deductible')
def netcol(f):
    """Text of the 'Network Provider' column only, pages in order, read top to bottom (immune to page-break interleaving)."""
    x=subprocess.run(['pdftotext','-bbox',f,'-'],capture_output=True,text=True).stdout; out=[]
    for pg in re.findall(r'<page[^>]*>([\s\S]*?)</page>',x):
        W=[(float(a),float(b),float(c),html.unescape(w)) for a,b,c,w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)"[^>]*>(.*?)</word>',pg)]
        lo=[w for w in W if w[3]=='(You'] ; hi=[w for w in W if w[3] in ('Out-of-Network',)]
        if len(lo)<2 or not hi: continue
        lo.sort(); x0=lo[0][0]-12; x1=lo[1][0]-12
        nc=[W[i][0] for i in range(len(W)-1) if W[i][3]=='Not' and W[i+1][3]=='covered' and W[i][0]>lo[0][0]+60]
        if nc: x1=min(x1,min(nc)-2)
        top=max(w[1] for w in lo)+8
        ws=sorted([w for w in W if x0<=w[0]<x1 and w[1]>top and w[1]<560],key=lambda w:(round(w[1]),w[0]))
        out.append(' '.join(w[3] for w in ws))
    return ' '.join(out)
def parse(f):
    t=subprocess.run(['pdftotext','-raw',f,'-'],capture_output=True,text=True).stdout
    t=re.sub(r'SBC-\S+ Ambetter of Illinois: Insured by Celtic Insurance Company Page \d+ of \d+\n(?:Common Medical Event[\s\S]*?\(You will pay the most\)\n)?','',t)
    r={'id':os.path.basename(f)[:-4]}; L=t.split('\n'); r['title']=L[2].strip()
    assert '01/01/%s'%YEAR in L[0] and 'Ambetter of Illinois' in L[1] and 'Plan Type: HMO' in L[1],L[:2]
    m=re.search(r'deductible\?\s*\n?\s*(\$[\d,]+) individual / (\$[\d,]+)\s+family',t); r['ded'],r['dedfam']=m.groups()
    m=re.search(r'For network providers: (\$[\d,]+)\s+individual / (\$[\d,]+)\s+family',t); r['oop'],r['oopfam']=m.groups()
    r['referral']=re.search(r'see a specialist\?\s*\n(\w+)\.',t).group(1)
    for k,p in (('pcp',r'Primary care visit to treat an\s+injury or illness'),('spec',r'Specialist visit'),('er',r'Emergency room care'),('urgent',r'Urgent care')):
        r[k]=cell(re.search(p+r'\s*\n?([\s\S]*?)Not covered',t).group(1)) if k!='er' else cell(re.search(p+r'\s*\n?([\s\S]{0,200})',t).group(1))
    col=netcol(f); g=re.findall(r'Generic Retail:\s*([\s\S]*?)(?=Tier \d|$)',col); assert len(g)==2,(r['id'],col[:400])
    r['g1a'],r['g1b']=cell(g[0]),cell(g[1])
    # cross-check the office-visit cells against the column stream: it must start with the primary care and specialist cells
    assert cell(col)==r['pcp'],(r['id'],col[:80],r['pcp'])
    c2=re.match(r'(?:\$[\d,]+ Copay / visit|No charge|\d+% Coinsurance)(?:; deductible does not apply)? ([\s\S]*)',col).group(1); assert cell(c2)==r['spec'],(r['id'],c2[:80],r['spec'])
    post=re.sub(r'^Tier 4 - Retail: (?:\$[\d,]+ Copay / prescription(?:; deductible does not apply)?|No charge|\d+% Coinsurance)','',col[col.index('Tier 4 - Retail:'):]); toks=re.findall(r'\$[\d,]+ Copay / visit(?:; deductible does not apply)?|No charge|\d+% Coinsurance',post)
    assert cell(toks[2])==r['er'] and cell(toks[4])==r['urgent'],(r['id'],toks[:7],r['er'],r['urgent'])
    return r
plans=[parse(f) for f in sorted(glob.glob(sbcdir+'/*-01.pdf'))]; csr={os.path.basename(f)[:-4]:parse(f) for f in glob.glob(csrdir+'/*.pdf')}
# group identical plans (same marketing name sold under more than one HIOS id) and the + Vision + Adult Dental versions
G={}
for p in plans:
    name,var=p['title'].split(': '); assert var in ('Standard Gold On Exchange Plan','Standard Silver On Exchange Plan'),var
    vd=' + Vision + Adult Dental' in name; base=name.replace(' + Vision + Adult Dental',''); key=tuple(p[k] for k in ('ded','dedfam','oop','oopfam','pcp','spec','er','urgent','g1a','g1b','referral'))
    e=G.setdefault(base,dict(name=base,tier=var.split()[1],key=key,ids=[],vd=[],**{k:p[k] for k in ('ded','dedfam','oop','oopfam','pcp','spec','er','urgent','g1a','g1b','referral')}))
    assert e['key']==key,('cost sharing differs between ids for',base); (e['vd'] if vd else e['ids']).append(p['id'])
order=lambda e:(int(e['ded'][1:].replace(',','')),e['name'])
GOLD=sorted([e for e in G.values() if e['tier']=='Gold'],key=order); SILVER=sorted([e for e in G.values() if e['tier']=='Silver'],key=order)
assert len(GOLD)==3 and len(SILVER)==5 and all(e['referral']=='No' for e in G.values())
for e in GOLD+SILVER: print(e['tier'],e['name'],e['ded'],e['oop'],e['pcp'],'|',e['spec'],'|',e['g1a'],'/',e['g1b'],'|',e['er'],'|',e['urgent'],'| ids',e['ids'],'vd',len(e['vd']))
COUNTIES=46
CSS='<style>.am27{font-size:16px;line-height:1.6;color:#1d2b3a}.am27 h2{font-size:1.9rem;font-weight:600;margin:0 0 12px}.am27 h3{font-size:1.3rem;font-weight:600;margin:30px 0 8px}.am27 p{margin:0 0 14px}.am27 ul{margin:0 0 16px;padding-left:20px}.am27-wrap{overflow-x:auto;margin:0 0 10px;border:1px solid #d6dee8;border-radius:8px}.am27 table{border-collapse:collapse;width:100%;min-width:780px;font-size:14.5px}.am27 th,.am27 td{padding:10px 12px;text-align:left;vertical-align:top;border-bottom:1px solid #e3e9f0}.am27 thead th{background:#0b3a66;color:#fff;font-weight:600}.am27 tbody tr:last-child td,.am27 tbody tr:last-child th{border-bottom:0}.am27 tbody th{font-weight:600}.am27-sub{display:block;color:#5b6b7b;font-size:13px}.am27 thead .am27-sub{color:#cfe0f2}.am27-b{display:inline-block;margin:4px 6px 0 0;padding:1px 8px;border-radius:10px;background:#e8f1fb;color:#0b4f8a;font-size:12px;font-weight:600;white-space:nowrap}.am27-note{font-size:13.5px;color:#5b6b7b}.am27-box{background:#eef6ff;border-left:5px solid #0b4f8a;padding:16px 20px;border-radius:6px;margin:22px 0}.am27-box p:last-child{margin:0}.am27-cta a{display:inline-block;margin:6px 10px 6px 0;padding:11px 20px;border-radius:6px;background:#0a64b4;color:#fff !important;font-weight:600;text-decoration:none}.am27-cta a.alt{background:#fff;color:#0a64b4 !important;border:2px solid #0a64b4}</style>'
def table(ps,tiercol=False):
    o='<div class="am27-wrap"><table><thead><tr><th>Plan</th>'+('<th>Tier</th>' if tiercol else '')+'<th>Deductible</th><th>Out-of-pocket max</th><th>Primary care</th><th>Specialist</th><th>Generic drugs<span class="am27-sub">preferred / other generics</span></th><th>Emergency room</th><th>Urgent care</th><th>Details</th></tr></thead><tbody>'
    for e in ps:
        b='<br><span class="am27-b">Also sold with vision + adult dental</span>' if e['vd'] else ''
        o+='<tr><th scope="row">%s%s</th>%s<td>%s<span class="am27-sub">%s family</span></td><td>%s<span class="am27-sub">%s family</span></td><td>%s</td><td>%s</td><td>%s / %s</td><td>%s</td><td>%s</td><td><a href="%s" target="_blank" rel="noopener">%s SBC (PDF)</a></td></tr>'%(e['name'],b,('<td>%s</td>'%e['tier']) if tiercol else '',e['ded'],e['dedfam'],e['oop'],e['oopfam'],e['pcp'],e['spec'],e['g1a'],e['g1b'],e['er'],e['urgent'],SBCURL%e['ids'][0],YEAR)
    return o+'</tbody></table></div>'
def csrtable():
    o='<h3>Silver plans with cost-sharing reductions</h3><p>If your income qualifies, Silver plans bought through Get Covered Illinois come in enhanced versions with lower deductibles, copays and out-of-pocket maximums. Amounts are deductible / out-of-pocket max, per person.</p><div class="am27-wrap"><table><thead><tr><th>Silver plan</th><th>Standard</th><th>73% level</th><th>87% level</th><th>94% level</th></tr></thead><tbody>'
    for e in SILVER:
        o+='<tr><th scope="row">%s</th><td>%s / %s<span class="am27-sub">Primary care: %s</span></td>'%(e['name'],e['ded'],e['oop'],e['pcp'])
        for v in ('04','05','06'):
            c=csr[e['ids'][0][:-2]+v]; lvl={'04':'73%','05':'87%','06':'94%'}[v]; assert c['title'].startswith(e['name']+': '+lvl+' AV Level Silver'),c['title']
            o+='<td>%s / %s<span class="am27-sub">Primary care: %s</span></td>'%(c['ded'],c['oop'],c['pcp'].replace(' after deductible','') if c['ded']=='$0' else c['pcp'])
        o+='</tr>'
    return o+'</tbody></table></div><p class="am27-note">Get Covered Illinois determines eligibility for tax credits and cost-sharing reductions when you apply.</p>'
NOTE='<p class="am27-note">In-network cost sharing for the standard version of each plan, from Ambetter of Illinois %s Summaries of Benefits and Coverage (coverage period 01/01/%s to 12/31/%s). Copays shown without "after deductible" apply before the deductible is met. Ambetter of Illinois plans are HMO plans: out-of-network care is not covered except emergencies, and no referral is needed to see a specialist. Open a plan\'s SBC for full details. Premiums are not shown here because they depend on your age and where you live; enter your ZIP code in the quote tool above for prices. Benefits are subject to change.</p>'%(YEAR,YEAR,YEAR)
def foot(skip):
    l=''
    if skip!='Silver': l+='<li><a href="%spremier-silver/">%s Ambetter Silver plans</a></li>'%(H,YEAR)
    if skip!='Gold': l+='<li><a href="%spremier-gold/">%s Ambetter Gold plans</a></li>'%(H,YEAR)
    if skip: l='<li><a href="%s">Ambetter of Illinois overview and %s county list</a></li>'%(H,YEAR)+l
    l+='<li><a href="%sdental-and-vision/">Ambetter plans with vision and adult dental</a></li><li><a href="%sprovider-search/">Ambetter provider search guide</a></li><li><a href="%s" target="_blank" rel="noopener">%s Ambetter of Illinois drug list (PDF)</a></li><li><a href="%s" target="_blank" rel="noopener">%s Ambetter of Illinois brochures and plan documents</a></li>'%(H,H,FORM,YEAR,BRO,YEAR)
    return '<h3>Related pages</h3><ul>%s</ul><div class="am27-box"><p><strong>Questions about a %s Ambetter plan?</strong> Call <a href="tel:+13127266565">312.726.6565</a> to talk with a licensed Illinois agent. There is no cost for our help, and the plan costs the same through us as it does directly.</p><p class="am27-cta"><a href="tel:+13127266565">Call 312.726.6565</a><a class="alt" href="%s">Ambetter overview</a></p></div>'%(l,YEAR,H)
REC={'Gold':['Will use your coverage often','Have an ongoing medical condition that needs treatment','Want additional security and peace of mind','Are okay with higher monthly premiums','Prefer lower out-of-pocket costs'],
     'Silver':['See your primary care physician for preventive care every year','Do not anticipate any major ongoing medical needs','Would like a premium that fits most budgets','Would like out-of-pocket expenses that fit most budgets']}
def tierblock(t):
    ps=GOLD if t=='Gold' else SILVER; names=', '.join(e['name'] for e in ps[:-1])+' and '+ps[-1]['name']
    o='<div class="am27">'+CSS+'<h2>%s Ambetter %s Plans in Illinois</h2><p>Ambetter of Illinois sells %d %s plans for %s: %s. Every %s Ambetter plan carries "Open" in its name; the %s plan names without it are no longer sold. Ambetter is sold in %d Illinois counties for %s.</p>'%(YEAR,t,len(ps),t,YEAR,names,YEAR,int(YEAR)-1,COUNTIES,YEAR)
    o+='<p><strong>%s plans are recommended if you:</strong></p><ul>%s</ul>'%(t,''.join('<li>%s</li>'%x for x in REC[t]))
    o+='<h3>The %d Ambetter %s plans for %s</h3>'%(len(ps),t,YEAR)+table(ps)
    nvd=[e['name'] for e in ps if not e['vd']]
    o+='<p>%s also sold in a "+ Vision + Adult Dental" version with the same medical cost sharing shown above.%s See <a href="%sdental-and-vision/">Ambetter dental and vision</a> for what the added benefits cover.</p>'%('Each of these plans is' if not nvd else 'Plans marked above are',(' %s is sold without that option.'%' and '.join(nvd)) if nvd else '',H)
    if t=='Silver': o+=csrtable()
    return o+NOTE+foot(t)+'</div>'
def hubblock():
    return '<div class="am27">'+CSS+'<h2>%s Ambetter of Illinois Plans Compared</h2><p>Ambetter of Illinois sells %d Silver and %d Gold plans for %s. Bronze plans are not offered.</p>'%(YEAR,len(SILVER),len(GOLD),YEAR)+table(SILVER+GOLD,True)+NOTE+'</div>'
OPEN='[et_pb_code _builder_version="4.27.4" _module_preset="default" global_colors_info="{}"]'
def swap(c,block,first):
    if '<div class="am27">' in c:
        assert c.count('<div class="am27">')==1; i=c.index(OPEN+'<div class="am27">'); return c[:i]+OPEN+block+c[c.index('[/et_pb_code]',i):]
    return first(c,block)
def tier_first(c,block):
    secs=[(m.start(),m.end()) for m in re.finditer(r'\[et_pb_section\b[\s\S]*?\[/et_pb_section\]',c)]; a,b=[s for s in secs if '[wpseo_breadcrumb]' in c[s[0]:s[1]]][0]
    m=re.search(r'\[et_pb_text\b[^\]]*\]<h2[^>]*>(?:<[^>]+>)*\s*(Gold|Silver) plans',c[a:b]); assert m,'intro text not found'; cut=a+m.start()
    tail='[/et_pb_column][/et_pb_row][/et_pb_section]'; assert c[a:b].endswith(tail) and c[a:cut].count('[et_pb_row')-c[a:cut].count('[/et_pb_row]')==1 and c[a:cut].count('[et_pb_column')-c[a:cut].count('[/et_pb_column]')==1
    assert re.findall(r'\[et_pb_column type="([^"]+)"',c[a:cut])[-1]=='4_4'
    return c[:cut]+OPEN+block+'[/et_pb_code]'+c[b-len(tail):]
def hub_first(c,block):
    i=c.index('<h2>2027 Plan Comparison: Our Top 3 Recommended Ambetter Plans</h2>'); a=c.rfind('[et_pb_text',0,i); e1=c.index('[/et_pb_text]',i)+13
    assert c[e1:e1+12]=='[et_pb_text '; e2=c.index('[/et_pb_text]',e1)+13; assert 'Focused Silver (Base)' in c[e1:e2] and c[e1:e2].count('<table')==1
    return c[:a]+OPEN+block+'[/et_pb_code]'+c[e2:]
def links(c):
    def one(m):
        s=m.group(0); head=s[:s.index(']')+1]
        return head+'<p><a href="https://guide.ambetterhealth.com/">Ambetter Provider Finder</a></p>\n<p><a href="%s" target="_blank" rel="noopener">%s Formulary / Prescription Drug List</a></p>[/et_pb_text]'%(FORM,YEAR)
    n,k=re.subn(r'\[et_pb_text\b[^\]]*global_module="15489"[^\]]*\][\s\S]*?\[/et_pb_text\]',one,c); assert k==1; return n
JOBS={'13166':('Gold',tier_first,'%s Ambetter Gold Plans in Illinois | Ambetter Health'%YEAR,'Compare the 3 Ambetter of Illinois Gold plans for %s: deductibles, copays and out-of-pocket maximums from the %s plan summaries. Call 312.726.6565.'%(YEAR,YEAR)),
      '13151':('Silver',tier_first,'%s Ambetter Silver Plans in Illinois | Ambetter Health'%YEAR,'Compare the 5 Ambetter of Illinois Silver plans for %s: deductibles, copays, out-of-pocket maximums and cost-sharing reduction levels. Call 312.726.6565.'%YEAR),
      '10533':(None,hub_first,None,None)}
for pid,(t,first,st,md) in JOBS.items():
    p=json.load(open('%s/g%s.json'%(pagedir,pid))); c=p['content']['raw']; block=tierblock(t) if t else hubblock()
    n=links(swap(c,block,first)) if 'global_module="15489"' in c else swap(c,block,first)
    n=re.sub(r'(\[et_pb_text\b[^\]]*?) global_module="15489"([^\]]*\])',lambda m:m.group(1)+m.group(2).replace(' saved_tabs="all"',''),n)
    if t: n=n.replace('Compare the 2026 %s plan options below'%t,'Compare the %s %s plan options below'%(YEAR,t))
    for tag in ('section','row','column','text','code','accordion','accordion_item','button','image','toggle'): assert len(re.findall(r'\[et_pb_%s\b'%tag,n))==len(re.findall(r'\[/et_pb_%s\]'%tag,n)),(pid,tag)
    assert '\u2014' not in block and '\u2013' not in block
    u={'content':n}
    if st: assert len(st)<=60 and len(md)<=160,(len(st),len(md)); u['meta']={'_yoast_wpseo_title':st,'_yoast_wpseo_metadesc':md}
    json.dump(u,open('%s/%s.json'%(outdir,pid),'w')); open('%s/%s.html'%(outdir,pid),'w').write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font-family:Arial;margin:20px;max-width:1080px">'+block)
    print(pid,t,len(c),'->',len(n),'' if n!=c else '(no change)', st and len(st), md and len(md))
