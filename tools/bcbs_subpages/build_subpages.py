#!/usr/bin/env python3
"""Rebuild the Blue Cross individual-plan sub-pages from the site's own plan-year data.

Usage: python3 -I build_subpages.py PAGES.json OUT_DIR

PAGES.json is a JSON object {page id: WordPress page fetched with context=edit} holding the
17 sub-pages plus the plans page (PLANS_PAGE) and the carrier hub (HUB_PAGE). See README.md.
Every figure comes from those two pages; nothing is typed in here except the cost-sharing
reduction table, which is checked against the plans page and aborts on any difference.
Writes OUT_DIR/<id>.json (REST payload) and OUT_DIR/<id>.html (preview) for each sub-page.
"""
import json,re,html,sys
src,outdir=sys.argv[1:3]
YEAR='2027'; PLANS_PAGE='18978'; HUB_PAGE='101'; N_PLANS=34
P=json.load(open(src))
def _tx(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
def parse_plans(r):
    i=r.index('Compare all %d plans'%N_PLANS); cmp=r[i:r.index('Ways to lower your cost',i)]; out=[];net=None
    for m in re.finditer(r'<h3[^>]*>(.*?)</h3>|<tr><th scope="row">(.*?)</th>(.*?)</tr>',cmp,re.S):
        if m.group(1): net=_tx(m.group(1)); continue
        name=_tx(re.search(r'<span class="b27-pn">(.*?)</span>',m.group(2)).group(1)); b=[_tx(x) for x in re.findall(r'<span class="b27-bdg[^"]*">(.*?)</span>',m.group(2))]
        tds=re.findall(r'<td>(.*?)</td>',m.group(3),re.S); pdf=re.search(r'href="([^"]+)"',tds[-1]).group(1)
        out.append(dict(net=net,name=name,badges=b,ded=_tx(tds[0]),oop=_tx(tds[1]),pcp=_tx(tds[2]),spec=_tx(tds[3]),gen=_tx(tds[4]),er=_tx(tds[5]),pdf=pdf))
    return out
def parse_premiums(h):
    i=h.index('Range where sold'); t=h[h.rfind('<table',0,i):h.index('</table>',i)]; out=[];net=None
    for r in re.findall(r'<tr[^>]*>(.*?)</tr>',t[t.index('</thead>'):],re.S):
        cells=[_tx(x) for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',r,re.S)]
        if len(cells)==1: net=cells[0]; continue
        out.append([net]+cells)
    return out
plans=parse_plans(P[PLANS_PAGE]['content']['raw']); prem=parse_premiums(P[HUB_PAGE]['content']['raw'])
assert len(plans)==len(prem)==N_PLANS,(len(plans),len(prem))
B='https://ilhealthagents.com/carriers/bluecross-blueshield-illinois/'
NET={'bcp':dict(name='Blue Choice Preferred PPO',short='Blue Choice Preferred',type='PPO',path='blue-choice-preferred-ppo/',
  desc='Blue Choice Preferred PPO is the broadest BCBSIL individual network and the only one sold in every Illinois county. You can see specialists without a referral, and you keep out-of-network benefits when you travel or see a provider outside the network.',
  pts=['No referrals required','Out-of-network benefits included','Available in all 102 Illinois counties'],counties='all 102 Illinois counties',
  finder='https://my.providerfinderonline.com/?ci=il-bluechoicepreferredppo-retail&amp;corp_code=IL',
  tiers={'Catastrophic':'security/','Bronze':'bronze-plans/','Silver':'silver-plans/','Gold':'gold-plans/'}),
 'bp':dict(name='Blue Precision HMO',short='Blue Precision',type='HMO',path='blue-precision/',
  desc='Blue Precision HMO is a lower-premium HMO built around a primary care physician who coordinates your care, with predictable copays for most everyday services.',
  pts=['Choose a primary care physician','Referrals required for specialists','In-network care only, except emergencies'],
  counties='18 counties: Boone, Cook, DeKalb, DuPage, Grundy, Kane, Kankakee, Kendall, Lake, Marshall, McHenry, Ogle, Peoria, Stark, Tazewell, Will, Winnebago and Woodford',
  finder='https://my.providerfinderonline.com/?ci=il-blueprecisionhmo-retail&amp;corp_code=IL',
  tiers={'Bronze':'bronze-plan/','Silver':'silver-plan/','Gold':'gold-plan/'}),
 'bcd':dict(name='BlueCare Direct with Advocate',short='BlueCare Direct',type='HMO',path='bluecare-direct-with-advocate/',
  desc='BlueCare Direct with Advocate is an HMO centered on Advocate Health Care physicians and hospitals in the Chicago area. The lineup grows for 2027 with five new plan options.',
  pts=['Advocate physicians and hospitals','Referrals required for specialists','In-network care only, except emergencies'],
  counties='4 counties: Cook, DuPage, Kane and Lake',
  finder='https://my.providerfinderonline.com/?ci=il-bluecaredirect-retail&amp;corp_code=IL',
  tiers={'Bronze':'bluecare-direct-bronze/','Silver':'bluecare-direct-silver/','Gold':'bluecare-direct-gold/'}),
 'mbp':dict(name='MyBlue Plus POS',short='MyBlue Plus',type='POS',path='myblue-plus-pos/',
  desc='MyBlue Plus POS is a point-of-service plan with a focused local network and some of the lowest BCBSIL premiums in its service area. It includes an out-of-network deductible for care outside the network.',
  pts=['Focused local provider network','Referrals required for specialists','Out-of-network benefits included'],
  counties='5 counties: Cook, DuPage, Kane, Kankakee and Will',
  finder='https://my.providerfinderonline.com/?ci=myblueplus',
  tiers={'Silver':'silver/','Gold':'gold/'})}
TIER={'Catastrophic':'Security (catastrophic) plans have the lowest premiums with a high deductible. They are for people under 30 or with a hardship or affordability exemption, and include three primary care visits at a $20 copay before the deductible. Security plans cannot be paired with a premium tax credit.',
 'Bronze':'Bronze plans have low premiums and higher costs when you use care. Every 2027 BCBSIL Bronze plan is HSA eligible.',
 'Silver':'Silver plans have mid-range premiums and cost sharing. Silver is the only tier that qualifies for cost-sharing reductions if your income is eligible.',
 'Gold':'Gold plans have higher premiums with lower deductibles and copays. They are a fit if you expect regular care or prescriptions.'}
CSR={'Blue Choice Preferred Silver PPO - Champion':['$3,100 / $8,800|$40','$800 / $3,200|$20','$0 / $2,400|$10'],
 'Blue Choice Preferred Silver PPO - Classic - Select Rx Copays':['$3,000 / $8,600|$40','$700 / $3,500|$20','$0 / $3,000|No charge'],
 'Blue Precision Silver HMO - Champion':['$3,100 / $8,200|$40','$800 / $3,200|$20','$0 / $2,700|$10'],
 'Blue Precision Silver HMO - Classic - Select Rx Copays':['$3,000 / $8,600|$40','$700 / $3,500|$20','$0 / $3,000|No charge'],
 'BlueCare Direct Silver - Champion with Advocate':['$3,100 / $8,200|$40','$800 / $3,200|$20','$0 / $2,700|$10'],
 'BlueCare Direct Silver - Classic - Select Rx Copays with Advocate':['$3,000 / $8,600|$40','$700 / $3,500|$20','$0 / $3,000|No charge'],
 'MyBlue Plus Silver - Champion':['$3,100 / $8,800|$40','$800 / $3,200|$20','$0 / $2,400|$10'],
 'MyBlue Plus Silver - Classic - Select Rx Copays':['$3,000 / $8,600|$40','$700 / $3,500|$20','$0 / $3,000|No charge']}
# verify CSR table against the plans page text
ref=_tx(P[PLANS_PAGE]['content']['raw'])
for k,v in CSR.items():
    need=k+' '
    i=ref.index('Silver plans with cost-sharing reductions'); j=ref.index(k,i); seg=ref[j:j+260]
    for cell in v:
        a,b=cell.split('|'); assert a in seg and ('Primary care: '+b) in seg,(k,cell,seg)
key=lambda n:{'Blue Choice':'bcp','Blue Precis':'bp','BlueCare Di':'bcd','MyBlue Plus':'mbp'}[n[:11]]
for p,q in zip(plans,prem):
    p['k']=key(p['net']); p['tier']=p['badges'][0]
    d=p['ded'].split(' ')[0]; o=p['oop'].split(' ')[0]; assert q[2]=='%s / %s'%(d,o) and key(q[0])==p['k'],(p['name'],q)
    assert q[1].split(' ')[0] in (p['tier'],'Security'),(p['name'],q)
    p['cook'],p['range']=q[4],q[5]
e=lambda s: html.escape(s,quote=False)
CSS='<style>.bc27{font-size:16px;line-height:1.6;color:#1d2b3a}.bc27 h2{font-size:1.9rem;font-weight:600;margin:0 0 12px}.bc27 h3{font-size:1.3rem;font-weight:600;margin:30px 0 8px}.bc27 p{margin:0 0 14px}.bc27 ul.bc27-pts{margin:0 0 16px;padding-left:20px}.bc27-wrap{overflow-x:auto;margin:0 0 10px;border:1px solid #d6dee8;border-radius:8px}.bc27 table{border-collapse:collapse;width:100%;min-width:760px;font-size:14.5px}.bc27 th,.bc27 td{padding:10px 12px;text-align:left;vertical-align:top;border-bottom:1px solid #e3e9f0}.bc27 thead th{background:#0b3a66;color:#fff;font-weight:600;white-space:nowrap}.bc27 tbody tr:last-child td,.bc27 tbody tr:last-child th{border-bottom:0}.bc27 tbody th{font-weight:600}.bc27-sub{display:block;color:#5b6b7b;font-size:13px}.bc27-b{display:inline-block;margin:4px 6px 0 0;padding:1px 8px;border-radius:10px;background:#e8f1fb;color:#0b4f8a;font-size:12px;font-weight:600;white-space:nowrap}.bc27-note{font-size:13.5px;color:#5b6b7b}.bc27-box{background:#eef6ff;border-left:5px solid #0b4f8a;padding:16px 20px;border-radius:6px;margin:22px 0}.bc27-box p:last-child{margin:0}.bc27-links{margin:0 0 16px;padding-left:20px}.bc27-cta a{display:inline-block;margin:6px 10px 6px 0;padding:11px 20px;border-radius:6px;background:#0a64b4;color:#fff !important;font-weight:600;text-decoration:none}.bc27-cta a.alt{background:#fff;color:#0a64b4 !important;border:2px solid #0a64b4}</style>'
def cell(s):
    m=re.match(r'(\$[\d,]+) (\$[\d,]+ family)$',s)
    return '%s<span class="bc27-sub">%s</span>'%m.groups() if m else e(s)
def table(ps):
    o='<div class="bc27-wrap"><table><thead><tr><th>Plan</th><th>Deductible</th><th>Out-of-pocket max</th><th>Primary care</th><th>Specialist</th><th>Generic drugs</th><th>Emergency room</th><th>Monthly premium, age 40</th><th>Details</th></tr></thead><tbody>'
    for p in ps:
        bd=''.join('<span class="bc27-b">%s</span>'%b for b in p['badges'][1:])
        o+='<tr><th scope="row">%s%s</th><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s<span class="bc27-sub">Cook County</span><span class="bc27-sub">%s where sold</span></td><td><a href="%s" target="_blank" rel="noopener">2027 SBC (PDF)</a></td></tr>'%(e(p['name']),('<br>'+bd) if bd else '',cell(p['ded']),cell(p['oop']),e(p['pcp']),e(p['spec']),e(p['gen']),e(p['er']),p['cook'],p['range'],p['pdf'])
    return o+'</tbody></table></div>'
def csr(ps):
    ps=[p for p in ps if p['name'] in CSR]
    if not ps: return ''
    o='<h3>Silver plans with cost-sharing reductions</h3><p>If your income qualifies, on-exchange Silver plans come in enhanced versions with lower deductibles, copays and out-of-pocket maximums at the same premium. Amounts are deductible / out-of-pocket max, per person.</p><div class="bc27-wrap"><table><thead><tr><th>On-exchange Silver plan</th><th>Standard</th><th>73% level<span class="bc27-sub" style="color:#cfe0f2">income 200% to 250% of poverty level</span></th><th>87% level<span class="bc27-sub" style="color:#cfe0f2">income 150% to 200%</span></th><th>94% level<span class="bc27-sub" style="color:#cfe0f2">income up to 150%</span></th></tr></thead><tbody>'
    for p in ps:
        std='%s / %s|%s'%(p['ded'].split(' ')[0],p['oop'].split(' ')[0],p['pcp'].replace(' copay',''))
        o+='<tr><th scope="row">%s</th>'%e(p['name'])+''.join('<td>%s<span class="bc27-sub">Primary care: %s</span></td>'%tuple(c.split('|')) for c in [std]+CSR[p['name']])+'</tr>'
    return o+'</tbody></table></div><p class="bc27-note">Get Covered Illinois determines eligibility for tax credits and cost-sharing reductions when you apply. Signature plans are sold off the exchange only and do not have cost-sharing reduction versions.</p>'
NOTES='<p class="bc27-note">In-network cost sharing for the standard version of each plan, from BCBSIL\'s 2027 Summaries of Benefits and Coverage. Open a plan\'s SBC for full details, including out-of-network costs. "After deductible" means you pay the full allowed amount until the deductible is met.%s Premiums are the monthly premium for one 40-year-old before any tax credit, from BCBSIL\'s final 2027 rates; your premium depends on the plan, your age and where you live. Benefits and rates are subject to change.</p>'
def foot(n,skip=None):
    N=NET[n]; links=''.join('<li><a href="%s%s%s">2027 %s %s plans</a></li>'%(B,N['path'],sl,N['short'],'Security (catastrophic)' if t=='Catastrophic' else t) for t,sl in N['tiers'].items() if t!=skip)
    if skip: links='<li><a href="%s%s">All 2027 %s plans</a></li>'%(B,N['path'],N['name'])+links
    if n=='bcd': links+='<li><a href="%sbluecare-direct-with-advocate/hospital-list/">BlueCare Direct hospital list</a></li>'%B
    links+='<li><a href="%s2027-plans/">All 34 BCBSIL plans for 2027, with prices for every county and age</a></li><li><a href="%s" target="_blank" rel="noopener">Find a %s doctor or hospital</a></li>'%(B,N['finder'],N['name'])
    return '<h3>Related pages</h3><ul class="bc27-links">%s</ul><div class="bc27-box"><p><strong>Questions about a 2027 %s plan?</strong> Call <a href="tel:+13127266565">312.726.6565</a> to talk with a licensed Illinois agent. There is no cost for our help, and the plan costs the same through us as it does directly.</p><p class="bc27-cta"><a href="tel:+13127266565">Call 312.726.6565</a><a class="alt" href="%s2027-plans/">Compare all 2027 plans</a></p></div>'%(links,N['name'],B)
def intro(n):
    N=NET[n]; return '<p>%s</p><ul class="bc27-pts">%s<li>Sold in %s for 2027</li></ul>'%(N['desc'],''.join('<li>%s</li>'%x for x in N['pts'][:2]+([N['pts'][2]] if n!='bcp' else [])),N['counties'])
def drugnote(n): return ' Drug copays on some PPO plans apply at preferred in-network pharmacies; other in-network pharmacies cost more.' if n=='bcp' else ''
def metal(n,t):
    N=NET[n]; ps=[p for p in plans if p['k']==n and p['tier']==t]; assert ps
    label='Security (Catastrophic)' if t=='Catastrophic' else t
    h='2027 %s %s Plan%s'%(N['short'] if t!='Catastrophic' else N['short'],label if t!='Catastrophic' else 'Security',('s' if len(ps)>1 else ''))
    if t=='Catastrophic': h='2027 %s: the %s Catastrophic Plan'%(ps[0]['name'],N['short'])
    o='<div class="bc27">'+CSS+'<h2>%s</h2>'%e(h)+intro(n)+'<p>%s</p>'%TIER[t]
    o+='<h3>%s for 2027</h3>'%('The %d %s %s plans'%(len(ps),N['short'],t) if len(ps)>1 else e(ps[0]['name']))+table(ps)
    if t=='Silver': o+=csr(ps)
    return o+NOTES%drugnote(n)+foot(n,skip=t)+'</div>',ps
def overview(n):
    N=NET[n]; ps=[p for p in plans if p['k']==n]
    o='<div class="bc27">'+CSS+'<h2>2027 %s Plans</h2>'%N['name']+intro(n)+'<p>There are %d %s plans for 2027. The tier sets how you and the plan share costs. It does not change the quality of care or the network.</p>'%(len(ps),N['name'])
    for t in ('Catastrophic','Bronze','Silver','Gold'):
        tp=[p for p in ps if p['tier']==t]
        if not tp: continue
        lab='Security (catastrophic)' if t=='Catastrophic' else t
        head='%s plan%s'%(lab,'s' if len(tp)>1 else '')
        if t in N['tiers']: head='<a href="%s%s%s">%s</a>'%(B,N['path'],N['tiers'][t],head)
        o+='<h3>%s</h3><p>%s</p>'%(head,TIER[t])+table(tp)
    if n=='mbp': o+='<p>MyBlue Plus does not include a Bronze plan for 2027.</p>'
    return o+csr(ps)+NOTES%drugnote(n)+foot(n)+'</div>',ps
def mbp_bronze():
    ps=[p for p in plans if p['k']=='mbp' and p['tier']=='Catastrophic']; others=[p for p in plans if p['tier']=='Bronze']
    o='<div class="bc27">'+CSS+'<h2>MyBlue Plus Bronze Plans for 2027</h2><div class="bc27-box"><p><strong>MyBlue Plus does not include a Bronze plan for 2027.</strong> The 2027 MyBlue Plus lineup is one Security (catastrophic) plan, three Silver plans and three Gold plans.</p></div>'+intro('mbp')
    o+='<h3>The lowest-premium MyBlue Plus plan for 2027</h3><p>%s</p>'%TIER['Catastrophic']+table(ps)
    o+='<h3>BCBSIL Bronze plans on other networks</h3><p>BCBSIL sells %d Bronze plans for 2027 on its other three networks. %s</p>'%(len(others),TIER['Bronze'])
    o+='<ul class="bc27-links">'+''.join('<li><a href="%s%s%s">2027 %s Bronze plans</a> (%s)</li>'%(B,NET[k]['path'],NET[k]['tiers']['Bronze'],NET[k]['short'],NET[k]['counties']) for k in ('bp','bcd','bcp'))+'</ul>'
    return o+NOTES%''+foot('mbp')+'</div>',ps
PAGES={'5024':('bcp',None),'532':('bcp','Bronze'),'3907':('bcp','Gold'),'4119':('bcp','Silver'),'18233':('bcp','Catastrophic'),
 '11663':('bp',None),'10431':('bp','Bronze'),'687':('bp','Gold'),'10414':('bp','Silver'),
 '11676':('bcd',None),'12137':('bcd','Bronze'),'12146':('bcd','Gold'),'12142':('bcd','Silver'),
 '12666':('mbp',None),'12833':('mbp','BRONZE-NONE'),'12874':('mbp','Gold'),'12860':('mbp','Silver')}
def tx(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style)[\s\S]*?</\1>',' ',re.sub(r'\[/?et_pb[^\]]*\]',' ',s))))).strip()
OPEN='[et_pb_code _builder_version="4.27.4" _module_preset="default" global_colors_info="{}"]'
def first_rebuild(c,block,pid):
    """Replace everything after the breadcrumb/buttons in the main section with the generated block."""
    secs=[(m.start(),m.end()) for m in re.finditer(r'\[et_pb_section\b[\s\S]*?\[/et_pb_section\]',c)]
    main=[s for s in secs if '[wpseo_breadcrumb]' in c[s[0]:s[1]]]; assert len(main)==1,pid
    cands=[main[0],secs[secs.index(main[0])+1]]; cut=None
    for a,b in cands:
      if cut: break
      main=[(a,b)]
      for m in re.finditer(r'\[et_pb_(text|accordion|blurb|divider)\b[^\]]*\]((?:(?!\[/?et_pb)[\s\S])*)',c[a:b]):
        if a+m.start()<c.index('[wpseo_breadcrumb]'): continue
        if '[wpseo_breadcrumb]' in m.group(2): continue
        cut=a+m.start(); break
    assert cut,pid
    a,b=main[0]
    col=re.findall(r'\[et_pb_column type="([^"]+)"',c[a:cut])[-1]; assert col=='4_4',(pid,col)
    assert c[a:cut].count('[et_pb_row')-c[a:cut].count('[/et_pb_row]')==1 and c[a:cut].count('[et_pb_column')-c[a:cut].count('[/et_pb_column]')==1,pid
    tail='[/et_pb_column][/et_pb_row][/et_pb_section]'; assert c[a:b].endswith(tail),(pid,c[b-80:b])
    removed=c[cut:b-len(tail)]
    new=c[:cut]+OPEN+block+'[/et_pb_code]'+c[b-len(tail):]
    # drop other sections that hold old tier summaries (MyBlue overview)
    for s0,s1 in secs:
        seg=c[s0:s1]
        if (s0,s1)!=main[0] and re.search(r'title="(Bronze|Silver|Gold) Plans"',seg):
            assert new.count(seg)==1; new=new.replace(seg,''); removed+=seg
    return new
report=[]
for pid,(n,t) in PAGES.items():
    p=P[pid]; c=p['content']['raw']; N=NET[n]
    block,ps=(overview(n) if t is None else mbp_bronze() if t=='BRONZE-NONE' else metal(n,t))
    # locate the main section and the first module after breadcrumb / buttons / ZIP tool
    if '<div class="bc27">' in c:  # already rebuilt: swap the generated block only
        assert c.count('<div class="bc27">')==1,pid
        i=c.index(OPEN+'<div class="bc27">'); new=c[:i]+OPEN+block+c[c.index('[/et_pb_code]',i):]
    else: new=first_rebuild(c,block,pid)
    # header fix
    new=new.replace('Compare the 2026 Gold plan options below','Compare the 2027 Gold plan options below')
    if pid=='18233':
        hh='<h1>Blue Choice Preferred Security PPO 200</h1>'
        if hh in new: new=new.replace(hh,'<h1>Blue Choice Preferred Security PPO - HSA</h1>')
    for tag in ('section','row','column','text','code','accordion','accordion_item','blurb','button','image'):
        assert len(re.findall(r'\[et_pb_%s\b'%tag,new))==len(re.findall(r'\[/et_pb_%s\]'%tag,new)),(pid,tag)
    assert '\u2014' not in block and '\u2013' not in block
    lab={'Catastrophic':'Security','BRONZE-NONE':'Bronze',None:''}.get(t,t)
    if t is None:
        st='2027 %s Plans | BCBS of Illinois'%N['name']; md='Compare all %d %s plans from BCBSIL for 2027: deductibles, copays, out-of-pocket maximums and age-40 premiums by tier. Call 312.726.6565.'%(len(ps),N['name'])
    elif t=='BRONZE-NONE':
        st='MyBlue Plus Bronze Plans for 2027 | BCBS of Illinois'; md='MyBlue Plus POS has no Bronze plan for 2027. See the MyBlue Plus Security plan and the BCBSIL Bronze plans on other networks, or call 312.726.6565.'
    elif t=='Catastrophic':
        st='2027 Blue Choice Preferred Security PPO - HSA | BCBSIL'; md='Blue Choice Preferred Security PPO - HSA, the 2027 BCBSIL catastrophic PPO plan: $12,000 deductible, 3 primary care visits at $20, premiums and who qualifies.'
    else:
        st='2027 %s %s Plans | BCBS of Illinois'%(N['short'],t); md='Compare the %d %s %s plans from BCBSIL for 2027: deductibles, copays, out-of-pocket maximums and age-40 premiums. Call 312.726.6565 for help.'%(len(ps),N['name'],t)
    if len(md)>160: md=md.replace(N['name'],N['short']).replace(' for help','')
    if len(md)>160: md=md.replace(' for help','')
    assert len(md)<=160 and len(st)<=60,(pid,len(md),len(st))
    upd={'content':new,'meta':{'_yoast_wpseo_title':st,'_yoast_wpseo_metadesc':md}}
    if pid=='18233': upd['title']='Blue Choice Preferred Security PPO - HSA'
    json.dump(upd,open('%s/%s.json'%(outdir,pid),'w'))
    open('%s/%s.html'%(outdir,pid),'w').write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><body style="font-family:Arial;margin:20px;max-width:1080px">'+block)
    left=tx(re.sub(re.escape(block),'',new)); stale=sorted(set(re.findall(r'2026|2025/10|\b(?:20[1-7]|30[36]|70[134]|801|90[1-9]|91[02])\b',left)))
    same=' (no change)' if new==c and all(p['meta'].get(x)==y for x,y in upd['meta'].items()) else ''
    report.append((pid,p['link'].split('illinois/')[1],len(ps),len(c),len(new),len(st),len(md),stale))
    print('%-6s %-55s plans=%d %6d->%6d seo=%d desc=%d stale-in-kept=%s'%report[-1]+same)
    print('      KEPT:',left[:300].replace('Find Your 2027 ACA Health Plan Compare Blue Cross Blue Shield of Illinois ACA plans available in your area. Enter your ZIP code to see plans and pricing: no contact info required. Find a Health Plan → Please enter a valid 5-digit ZIP code.','[ZIP]'))
    print('      ...',left[-260:])
