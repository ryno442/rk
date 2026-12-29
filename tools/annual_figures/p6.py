import re,sys,json
from taxlib import save,raw,S as TS
Q={d['id']:d for d in json.load(open(TS+'/../scan/Q.json'))}
ids=(13926,13683,14119,14649,17040,13638,19582,19392,19307,19913)
for i in ids: json.dump(Q[i],open('%s/q%d.json'%(TS,i),'w'))
oe=[d for d in Q.values() if d['slug']=='illinois-open-enrollment-deadlines'][0]['title']['raw']; print('OE title:',oe)
GO='--go' in sys.argv; fails=[]
def R(pid,subs):
    try:
        c=raw(pid); n=c
        for pat,rep,cnt in subs:
            k=len(re.findall(pat,n)); assert k==cnt,(pat[:60],k)
            n=re.sub(pat,lambda m,rep=rep: rep,n)
        print('== %d ok %d -> %d'%(pid,len(c),len(n)))
        if GO: save(pid,n)
    except AssertionError as e: fails.append(pid); print('!! FAIL',pid,e.args)
T='<a href="tel:+13127266565">312.726.6565</a>'
R(13926,[
 (r"A 40-year-old living in Chicago with an annual income of \$30,000 could pay just <strong>\$85 per month</strong> for a Silver plan after subsidies\. Without subsidies, the same plan would cost <strong>\$504 per month</strong>: a savings of \$419 each month\. This aligns with the earlier \$456 Silver plan premium mentioned, demonstrating that subsidies can cut costs by over 80%\.",
  "A single person in Chicago with an annual income of $30,000 is at about 188% of the federal poverty level. For 2027, that person is expected to pay about 6.2% of income, roughly <strong>$155 per month</strong>, toward the benchmark Silver plan. The tax credit covers the rest of that plan's premium.",1),
 (r"Individuals earning less than \$19,020 or families of four with incomes below \$39,000 qualify for Medicaid\.","Under the 2026 guidelines, adults earning up to about $22,025, or families of four with incomes up to about $45,540, qualify for Medicaid.",1),
 (r"Here's a quick look at how Silver plan prices differ depending on location:","Here's a quick look at how your choices differ depending on location:",1),
 (r"<th[^>]*>Average Monthly Premium</th>\s*","",1),(r"<td[^>]*>\$597</td>\s*","",1),(r"<td[^>]*>\$456</td>\s*","",1),
 (r"(?<=>)2025 Illinois Insurance Rate Changes(?=</h3>)","Illinois Insurance Rate Changes",1),
 (r"Illinois residents should be aware of possible premium increases for 2025\. In 2024, the state experienced an <strong>average rate increase of 11\.3%</strong>\. To manage these changes effectively:","Premiums change every year, and the change varies by insurer and plan. With the enhanced federal tax credits gone since the end of 2025, many households also pay a larger share of the premium. To manage these changes effectively:",1),
 (r"(<li><strong>Consider switching Metal Tiers\.</strong>) For instance, in Chicago, a 30-year-old could expect:\s*<ul[^>]*>\s*<li>Bronze plan: \$243/month</li>\s*<li>Silver plan: \$331/month</li>\s*<li>Gold plan: \$355/month\s*</li>\s*</ul>\s*</li>","<li><strong>Consider switching Metal Tiers.</strong> Bronze plans usually have the lowest premiums and Gold plans the highest, but prices vary by county and carrier, so compare all three before you renew.</li>",1)])
R(13683,[
 (r"For 2024, individual monthly premiums for a Silver plan generally range between \$400 and \$700\.","Prices change every year, so get a current quote for your age and county.",1),
 (r"<p>The average 2024 Marketplace rates are listed below\. Costs may be much lower for those who qualify for subsidies:</p>\s*<table[^>]*>[\s\S]*?</table>","<p>It depends on your age, county, household size and the plan you choose, and prices change every year. Costs may be much lower for those who qualify for subsidies. For a current quote, call a licensed Illinois agent at "+T+".</p>",1)])
R(14119,[
 (r"less predictable out-of-pocket expenses, capped at \$8,850 in 2024\.","less predictable out-of-pocket expenses. For 2027, the in-network out-of-pocket maximum on Illinois Medicare Advantage plans with drug coverage ranges from $2,150 to $9,850, depending on the plan.",1),
 (r"Out-of-Pocket Maximum \(2024\)","Out-of-Pocket Maximum (2027)",1),(r"<td>\$8,850 maximum</td>","<td>$2,150 to $9,850 in network on Illinois plans</td>",1)])
R(14649,[(r"updated regularly, including for 2025\.","updated regularly.",1)])
R(17040,[(r", updated for 2025, that you can use",", updated periodically, that you can use",1)])
R(13638,[(r"Starting January 2025, new regulations like","Since January 2025, regulations like",1)])
R(19582,[(r'/insurance-news/best-health-insurance-plans-for-families-in-2025/','/insurance-news/best-health-insurance-plans-for-families-illinois/',1),(r'>Best Health Insurance Plans for Families in 2025</a>','>Best Health Insurance Plans for Illinois Families in 2027</a>',1)])
for pid in (19392,19307,19913):
    R(pid,[(r'/insurance-news/open-enrollment-2025-deadlines-in-illinois/','/insurance-news/illinois-open-enrollment-deadlines/',1),(r'>Open Enrollment 2025 Deadlines in Illinois</a>','>%s</a>'%oe,1)])
print('FAILS',fails)
