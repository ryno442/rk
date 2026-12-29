import json,re,sys
cur,gridj,out=sys.argv[1:4]
p=json.load(open(cur)); c=p['content']['raw']; n=c
G={x['name']:x for x in json.load(open(gridj)) if x['name']}
def money(s): 
    a=s.split(' / ')[0]; assert a.endswith('.00'); return a[:-3]
def g(name,key): return G[name][key]
def rep(a,b,k=1):
    global n; assert n.count(a)==k,(n.count(a),a[:90]); n=n.replace(a,b)
GRID='https://ilhealthagents.com/wp-content/uploads/2026/12/Oscar-2027-Illinois-Plan-Grid.pdf'
NET='https://ilhealthagents.com/wp-content/uploads/2026/12/Oscar-2027-Illinois-Network-Overview.pdf'
# every base plan charges $0 for virtual care in the grid
base=[x for x in G.values() if 'CSR' not in x['name']]; assert all(x['Oscar Virtual Care']=='$0.00' for x in base) and len(base)>=20
assert g('Silver Core Plan (Choice)','Deductible (Individual / Family)')==g('Silver Core Plan (Select)','Deductible (Individual / Family)')
# --- what's new box
rep('<p class="sub">Updated November 2026</p>','<p class="sub">Updated December 2026</p>')
rep('<li><strong>Ambetter</strong> filed to leave Cook County for 2027 while expanding downstate.</li>','')
rep('Oscar is staying in the same nine Chicago-area counties, so it is one of the main options for Cook County shoppers who are being moved.','Oscar is staying in the Chicago area, so it is one of the main options for shoppers who are being moved.')
rep('<p>In its 2027 rate filing, Oscar listed Cook, DuPage, Kane, Kendall, Lake, McHenry, Will, Grundy and Kankakee counties. It is','<p>Oscar\'s 2027 Illinois network overview maps six counties: Cook, DuPage, Kane, Kendall, Lake and Will. Enter your ZIP code above to confirm plans where you live. Oscar is')
rep('<div class="pl">Most plans</div>','<div class="pl">All 2027 plans</div>')
rep(' Virtual care is not $0 on HSA or Secure plans.','')
rep('<strong>Choice</strong> covers more of the Chicago area and includes <a href="/individual-health-insurance/endeavor-health/">Endeavor Health</a> and UChicago Medicine. <strong>Select</strong> is Cook County only and does not include Endeavor or UChicago. Both include Advocate, Loyola and Mount Sinai. See the hospital table below,',
    '<strong>Choice</strong> has the longer hospital list. <strong>Select</strong> has most of the same hospitals, including Advocate, <a href="/individual-health-insurance/endeavor-health/">Endeavor Health</a>, UChicago Medicine and Mount Sinai, but Oscar\'s 2027 list leaves Gottlieb Memorial, Loyola Center for Health and MacNeal off Select. Each plan is sold in a Choice and a Select version. See the hospital table below,')
# --- intro + highlights
rep('including tailored Chronic Condition and Diabetes plans,','including a plan built for members with diabetes,') if n.count('including tailored Chronic Condition and Diabetes plans,')==1 else None
rep('<p><a href="https://ilhealthagents.com/wp-content/uploads/2025/10/Illinois___Individual___Family_Plans___2026.pdf" target="_blank" rel="noopener">Download the 2026 plan grid (PDF)</a></p>','<p><a href="%s" target="_blank" rel="noopener">Download the 2027 plan grid (PDF)</a></p>'%GRID)
rep('Chronic Condition &amp; Diabetes plans</strong>: tailored benefits like capped insulin costs and $0 PCP visits','Diabetes plan</strong>: capped insulin costs and $0 primary care visits')
# --- plan suites: three -> four
rep('Within each tier there are 3 plan suites you can choose from. The plan suites range from Simple to Elite. The difference between them is the breakout of coinsurance and copays.','Oscar groups its plans into four plan types: Simple, Simple Clinical, Classic and Elite. The difference between them is how your costs are split between coinsurance and copays.')
i=n.index('<h2><strong>CHOOSING YOUR PLAN SUITE</strong></h2>'); a=n.index('[et_pb_row column_structure="1_3,1_3,1_3"',i); b=n.index('[/et_pb_row]',a)+12; row=n[a:b]
assert row.count('[et_pb_column type="1_3"')==3 and 'SIMPLE' in row and 'ELITE' in row
cols=re.findall(r'\[et_pb_column type="1_3"[\s\S]*?\[/et_pb_column\]',row); assert len(cols)==3
def col(title,text): 
    x=re.sub(r'<h2>[\s\S]*?</p>','<h2><span style="color: #000000;"><strong>%s</strong></span></h2>\n<p>%s</p>'%(title,text),cols[0]); assert x.count(title)==1; return x.replace('type="1_3"','type="1_4"')
new=row[:row.index(cols[0])].replace('column_structure="1_3,1_3,1_3"','column_structure="1_4,1_4,1_4,1_4"')+col('SIMPLE','Budget-friendly coverage with lower monthly premiums. When you need care, you pay a bigger share of the cost.')+col('SIMPLE CLINICAL','Extra savings for people with chronic conditions. You pay less out of pocket for the care you need regularly, like the Silver Simple Diabetes plan.')+col('CLASSIC','Everyday coverage with a mix of copays and coinsurance. For example, you may have a copay for labs and coinsurance for a hospital stay.')+col('ELITE','$0 medical deductible. Higher premiums and regular copays mean fewer surprises when you get care.')+'[/et_pb_row]'
n=n[:a]+new+n[b:]
# --- diabetes + virtual care
rep('$0 primary care and specialist visits</strong> related to diabetes management','$0 primary care visits</strong>, with $40 specialist visits on the standard Silver Simple Diabetes plan')
assert g('Silver Simple Diabetes (Choice)','PCP')=='$0.00' and g('Silver Simple Diabetes (Choice)','Specialist Office Visit')=='$40.00'
rep('for most plans (excludes HSA and Secure plan types)','on every plan in Oscar\'s 2027 Illinois plan grid')
rep('Virtual visits are $0 on most plans and cover','Virtual visits are $0 on Oscar\'s 2027 Illinois plans and cover') if n.count('Virtual visits are $0 on most plans and cover')==1 else None
# --- hospital table
H=[('COOK',[("Advocate Children's Hospital",1),('Advocate Christ Hospital and Medical Center',1),('Advocate Lutheran General Hospital',1),('Advocate Trinity Hospital',1),("Comer Children's Hospital",1),('Evanston Hospital',1),('Glenbrook Hospital',1),('Gottlieb Memorial Hospital',0),('Ingalls Memorial Hospital',1),('Jackson Park Hospital &amp; Medical Center',1),('Loretto Hospital',1),('Loyola Center for Health',0),('MacNeal Hospital',0),('Mount Sinai Hospital Medical Center',1),('Northwest Community Hospital',1),('University of Chicago Medical Center',1)]),
   ('DUPAGE',[('Advocate Good Samaritan Hospital',1),('Edward Hospital',1)]),('KANE',[('Advocate Sherman Hospital',1)]),('LAKE',[('Advocate Condell Medical Center',1),('Highland Park Hospital',1)]),('WILL',[('Silver Cross Hospital',1)])]
assert sum(len(x[1]) for x in H)==22
Y='<span style="color:#22a722;font-weight:bold;">\u2713</span>'; N='<span style="color:#c0392b;font-weight:bold;">\u2717</span>'
t='<div style="overflow-x:auto;-webkit-overflow-scrolling:touch;"><table width="100%" border="1" style="width: 100%; ">\n<tbody>\n<tr><td style="width: 68%;"><strong>COUNTY</strong></td><td style="width: 16%;">Choice</td><td style="width: 16%;">Select</td></tr>\n'
for cty,hs in H:
    t+='<tr><td><strong>%s</strong></td><td></td><td></td></tr>\n'%cty
    for h,s in hs: t+='<tr><td>%s</td><td>%s</td><td>%s</td></tr>\n'%(h,Y,Y if s else N)
t+='</tbody>\n</table></div>'
i=n.index("<h2><strong>Oscar's Hospital Network</strong></h2>"); e=n.index('[/et_pb_text]',i); old=n[i:e]; assert old.count('<table')==1 and 'Advocate Illinois Masonic' in old
n=n[:i]+"<h2><strong>Oscar's 2027 Hospital Network</strong></h2>\n<p>Oscar sells its Illinois plans on two networks, <strong>Choice</strong> and <strong>Select</strong>. This is Oscar's 2027 participating hospital list for Cook, DuPage, Kane, Lake and Will counties. Three Cook County hospitals are on Choice only.</p>\n"+t+'\n<p>Source: <a href="%s" target="_blank" rel="noopener">Oscar 2027 Network Overview: Illinois (PDF)</a>. Networks can change, so confirm your doctors and hospitals in Oscar\'s provider search before you enroll.</p>'%NET+n[e:]
# --- scoring text
rep('Oscar&#x27;s most recent published service areas put the Choice network in Cook, DuPage, Kane, Kendall, Lake, and Will counties and the Select network in Cook only. We score Choice a full point above Select, because a Select plan can be a real limit if your specialists are outside its list.','Oscar&#x27;s 2027 network overview maps Cook, DuPage, Kane, Kendall, Lake and Will counties. We score Choice a full point above Select, because Select has the shorter hospital list and can be a real limit if your doctors are outside it.')
rep('Only available on Select and the highest deductible here at $9,000.','The highest deductible here at $9,000, and also sold on Choice.')
# --- rating cards
rep('Representative 2026 plans; single, in-network figures.','Five of the 2027 plans are shown below; single, in-network figures from Oscar&#x27;s 2027 plan grid.' if 'Oscar&#x27;s' in n[n.index('<h2>Top 2027 Oscar plans'):][:400] else "Five of the 2027 plans are shown below; single, in-network figures from Oscar's 2027 plan grid.")
def card(h3,tag,metal,name,badge=''):
    x=G[name]; return '<div class="apr-pc"><div class="apr-pc-head"><h3>%s%s</h3><p class="apr-tag">%s</p></div><div class="apr-pc-body"><div class="apr-specs"><div class="apr-sl">Metal level</div><div class="apr-sv">%s</div><div class="apr-sl">Network</div><div class="apr-sv">Oscar Choice</div><div class="apr-sl">Plan type</div><div class="apr-sv">HMO</div><div class="apr-sl">Deductible (single)</div><div class="apr-sv">%s</div><div class="apr-sl">Out-of-pocket max (single)</div><div class="apr-sv">%s</div><div class="apr-sl">HSA-eligible</div><div class="apr-sv">%s</div></div>'%(h3,badge,tag,metal,money(x['Deductible (Individual / Family)']),money(x['Out-of-Pocket Max (Individual / Family)']),x['HSA Compatible'])
NEW=[('Oscar Bronze Simple (Choice)','Oscar Bronze Simple (Choice)','Bronze','Bronze Simple (Choice)','HSA-compatible bronze: you pay 10% for most care after the $9,150 deductible.'),
     ('Oscar Bronze Simple - $5,200 Ded (Choice)','Oscar Bronze Classic (Choice)','Bronze','Bronze Classic (Choice)','$65 primary care and $40 urgent care copays, with a $7,500 deductible.'),
     ('Oscar Bronze Classic Standard','Oscar Bronze Elite + PCP Saver Plus (Choice)','Bronze','Bronze Elite + PCP Saver Plus (Choice)','$0 medical deductible and $50 primary care, with a separate $7,500 pharmacy deductible.'),
     ('Oscar Silver Classic','Oscar Silver Classic Rx (Choice)','Silver','Silver Classic Rx (Choice)','$40 primary care and $4 preferred generics. Cost-sharing reduction versions are available if you qualify.'),
     ('Oscar Secure Gold Classic Standard','Oscar Gold Classic Rx (Choice)','Gold','Gold Classic Rx (Choice)','The lowest out-of-pocket limit of the three 2027 golds, with $30 primary care.')]
assert g('Bronze Classic (Choice)','PCP')=='$65.00' and g('Bronze Classic (Choice)','Urgent Care')=='$40.00' and g('Bronze Simple (Choice)','PCP')=='10.00% after deductible'
assert g('Bronze Elite + PCP Saver Plus (Choice)','PCP')=='$50.00' and g('Bronze Elite + PCP Saver Plus (Choice)','Pharmacy Deductible (Individual / Family)').startswith('$7,500.00')
assert g('Silver Classic Rx (Choice)','PCP')=='$40.00' and g('Silver Classic Rx (Choice)','Rx Generic Preferred')=='$4.00' and 'Silver Classic Rx CSR 150 (Choice)' in G
assert g('Gold Classic Rx (Choice)','PCP')=='$30.00' and money(g('Gold Classic Rx (Choice)','Out-of-Pocket Max (Individual / Family)'))=='$9,200'
golds=[x for x in base if x['name'].startswith('Gold') and 'Choice' in x['name']]
assert min(int(money(x['Out-of-Pocket Max (Individual / Family)'])[1:].replace(',','')) for x in golds)==9200 and len({x['name'].split(' (')[0] for x in base if x['name'].startswith('Gold')})==3
starts=[m.start() for m in re.finditer(r'<div class="apr-pc">',n)]; assert len(starts)==5
for s,(oldform,h3,metal,name,tag) in reversed(list(zip(starts,NEW))):
    j=n.index('<div class="apr-rw">',s); n=n[:s]+card(h3,tag,metal,name)+n[j:]
    k=n.index('name="plan" value="',s); old='name="plan" value="%s"'%oldform; assert n[k:k+len(old)]==old,(n[k:k+90]); n=n[:k]+'name="plan" value="%s"'%h3+n[k+len(old):]
assert 'EPO' not in n and '2026 plan' not in n and 'Secure' not in n and 'nine' not in n and 'McHenry' not in n
for tag in ('section','row','column','text','code','button','image','divider'): assert len(re.findall(r'\[et_pb_%s\b'%tag,n))==len(re.findall(r'\[/et_pb_%s\]'%tag,n)),tag
assert '\u2014' not in n and '\u2013' not in n
T='Oscar Health Insurance in Illinois: 2027 Plans & Networks'; D='Oscar 2027 Illinois health plans: Bronze, Silver and Gold HMO plans on the Choice and Select networks in six Chicago-area counties. Compare plans by ZIP code.'
assert len(T)<=60 and 150<=len(D)<=160,(len(T),len(D))
json.dump({'content':n,'meta':{'_yoast_wpseo_title':T,'_yoast_wpseo_metadesc':D,'_yoast_wpseo_focuskw':'Oscar Illinois health insurance'}},open(out,'w')); print(len(c),'->',len(n),len(T),len(D))
