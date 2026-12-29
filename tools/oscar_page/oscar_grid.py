import sys,re,subprocess,json
f,out=sys.argv[1:3]
txt=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
plans=[]
for pg in txt.split('\f'):
    L=pg.split('\n')
    if not any(l.startswith('Deductible (Individual') for l in L): continue
    sec=next(l.strip() for l in L if re.match(r'\s*IL \| 2027 \|',l))
    bi=next(i for i,l in enumerate(L) if l.strip()=='The Basics')
    hdr=[l for l in L[:bi] if l.strip() and not re.match(r'\s*IL \| 2027|On-Exchange|Off-Exchange',l)]
    drow=next(l for l in L if l.startswith('Deductible (Individual'))
    cols=[m.start() for m in re.finditer(r'\$[\d,]+\.\d\d / ',drow)]
    # column centres from the deductible row
    cent=[m.start()+len(m.group(0))/2 for m in re.finditer(r'\$[\d,.]+ / \$[\d,.]+',drow)]
    names=['']*len(cent)
    for l in hdr:
        for m in re.finditer(r'\S(?:.*?\S)?(?=\s{3,}|$)',l):
            c=m.start()+len(m.group(0))/2; k=min(range(len(cent)),key=lambda i:abs(cent[i]-c)); names[k]=(names[k]+' '+m.group(0)).strip()
    rows={}
    lab=None
    for l in L[bi+1:]:
        if l.startswith('Oscar Chicago') or l.startswith('Some condition') or l.startswith('Oscar Medical'): break
        m=re.match(r'(\S.*?)\s{3,}(.*)',l)
        if m and not l.startswith(' '):
            lab=m.group(1); cells=['']*len(cent)
            rows[lab]=cells; rest=l
            for mm in re.finditer(r'\S(?:.*?\S)?(?=\s{3,}|$)',l[len(m.group(1)):]):
                c=len(m.group(1))+mm.start()+len(mm.group(0))/2; k=min(range(len(cent)),key=lambda i:abs(cent[i]-c)); cells[k]=(cells[k]+' '+mm.group(0)).strip()
        elif l.strip() and l.startswith(' ') :
            # continuation line: belongs to the next or previous labelled row; attach to nearest row with empty cell later
            pend=rows.setdefault('_cont',[]); pend.append(l)
    for i,n in enumerate(names):
        plans.append({'section':sec,'name':n,**{k:v[i] for k,v in rows.items() if k!='_cont'}})
json.dump(plans,open(out,'w'),indent=1)
print(len(plans))
for p in plans: print(p['section'][10:22],'|',p['name'],'|',p['Deductible (Individual / Family)'],'|',p['Out-of-Pocket Max (Individual / Family)'],'| pcp',p['PCP'],'| spec',p['Specialist Office Visit'],'| uc',p['Urgent Care'],'| lab',p['Lab Work'],'| gen',p['Rx Generic Preferred'],'| rxded',p['Pharmacy Deductible (Individual / Family)'],'| virt',p['Oscar Virtual Care'],'| hsa',p['HSA Compatible'])
