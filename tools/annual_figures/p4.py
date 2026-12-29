import sys,re
from taxlib import *
go=len(sys.argv)>1
def left(n,ks):
    for k in ks: print('  ',k,[re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',n[max(0,m.start()-80):m.start()+70])) for m in re.finditer(k,n)])
apply(16365,[
 ("Average wages below $65,000 per year","Average wages of no more than about $70,300 per year (2027)"),
 ("with an average annual wage of about $65,000 per employee","with an average annual wage of no more than about $70,300 per employee in 2027"),
 ("Average wages below $67,000;","Average wages of no more than about $70,300 (2027);"),
],show=r'\$6\d,000',dry=not go)
FPL={'$15,650':'$15,960','$21,597':'$22,025','$39,125':'$39,900','$62,600':'$63,840','$21,150':'$21,640','$29,187':'$29,863','$52,875':'$54,100','$84,600':'$86,560','$26,650':'$27,320','$36,777':'$37,702','$66,625':'$68,300','$106,600':'$109,280','$32,150':'$33,000','$44,367':'$45,540','$80,375':'$82,500','$128,600':'$132,000','$37,650':'$38,680','$51,957':'$53,378','$94,125':'$96,700','$150,600':'$154,720','$43,150':'$44,360','$59,547':'$61,217','$107,875':'$110,900','$172,600':'$177,440','$48,650':'$50,040','$67,137':'$69,055','$121,625':'$125,100','$194,600':'$200,160','$54,150':'$55,720','$74,727':'$76,894','$135,375':'$139,300','$216,600':'$222,880'}
c=raw(15907)
swaps=[
 ("understanding changes to ACA subsidies in 2026 is essential","understanding the ACA subsidy rules for 2027 is essential"),
 ("Starting in 2026, if you underestimate your income and receive excess subsidies, you must repay the full amount.","Since 2026, if you underestimate your income and receive excess subsidies, you must repay the full amount."),
 (">2026 ACA Subsidy Income Limits by Household Size in Illinois</p>",">2026 ACA Subsidy Income Limits by Household Size in Illinois (last year's limits; the 2027 limits are in the table below)</p>"),
 ("For 2026, these calculations are based on the 2025 FPL guidelines.","For 2027 coverage, these calculations are based on the 2026 FPL guidelines published by HHS."),
 ("we break down the 2026 FPL guidelines","we break down the FPL guidelines used for 2027 coverage"),
 ("2027 Federal Poverty Level (FPL) Guidelines</h3>","Federal Poverty Level (FPL) Guidelines for 2027 Coverage</h3>"),
 ("Here’s a breakdown of the 2026 FPL thresholds by household size:","Here’s a breakdown of the FPL thresholds for 2027 coverage by household size:"),
 ("add $5,500 for each additional person","add $5,680 for each additional person"),
 ("The \"subsidy cliff\" makes its return in 2026, following the expiration of the 2025 subsidy enhancements.","The \"subsidy cliff\" returned in 2026, after the enhanced subsidies expired at the end of 2025, and it applies again in 2027."),
 ("earning $62,756, which is just 0.25% above","earning $64,000, which is just 0.25% above"),
 ("It’s estimated that 1.6 million people nationwide, about 6.7% of all ACA enrollees, will lose their subsidy eligibility in 2026 because their income exceeds 400% of the FPL.","It was estimated that 1.6 million people nationwide, about 6.7% of all ACA enrollees, would lose their subsidy eligibility in 2026 because their income exceeds 400% of the FPL."),
 ("the subsidy changes set for 2026.","the subsidy rules in effect for 2027."),
 ("The Marketplace uses the <strong>2025 Federal Poverty Guidelines</strong> to assess eligibility for 2026.","The Marketplace uses the <strong>2026 Federal Poverty Guidelines</strong> to assess eligibility for 2027."),
 ("This results in 224% FPL.","This results in 219% FPL."),
 ("Step 3: Understand the 2026 Subsidy Changes and Repayment Rules</h3>","Step 3: Understand the Subsidy Cliff and Repayment Rules</h3>"),
 ("Accurately projecting your income is especially important for 2026 because of major policy changes. One key change is the return of the","Accurately projecting your income is especially important for 2027 because of policy changes that took effect in 2026. One key change is the return of the"),
 ("Another critical change is the removal of repayment caps for excess premium subsidies starting in 2026.","Another critical change is the removal of repayment caps for excess premium subsidies, which took effect in 2026."),
 (" 2026 Subsidy Calculator</strong>"," Subsidy Calculator</strong>"),
 ("especially since repayment caps have been removed for 2026.","especially since repayment caps were removed starting in 2026."),
 ("enrollment and subsidy participation may drop in 2026.","enrollment and subsidy participation may keep dropping."),
 ("with monthly income limits of <strong>$1,366 for an individual</strong> or <strong>$1,845 for a couple</strong>","with monthly income limits of about <strong>$1,835 for an individual</strong> or <strong>$2,489 for a couple</strong> (138% of the 2026 poverty guideline; the limit updates each spring)"),
 ("With the enhanced subsidies set to expire in 2026, projecting","With the enhanced subsidies gone since 2026, projecting"),
 ("For instance, in 2025, subsidies are typically available if your MAGI falls between 100% and 400% of the FPL. However, newer rules may extend subsidies beyond this range if your premiums exceed 8.5% of your income.","For 2027, premium tax credits are available if your MAGI falls between 100% and 400% of the FPL. The temporary rule that extended help above 400% ended after 2025."),
]
n=yearshift(c,['alt="2026 ACA Subsidy Income Limits by Household Size in Illinois','2026 FIXES'],swaps)
for a,b in FPL.items():
    assert a in n,a
    n=n.replace(a,'\x01'+b[1:])
n=n.replace('\x01','$')
print(15907); left(n,(r'2026',r'2025',r'\$1,366|8\.5%|\$5,500'))
if go: save(15907,n)
c=raw(18070)
n=yearshift(c,[],[("Starting in <strong>2026</strong>, those repayment amounts will have <strong>no cap</strong>.","Since <strong>2026</strong>, those repayment amounts have <strong>no cap</strong>."),
 ("Starting in 2026, those repayment amounts will have no cap.","Since 2026, those repayment amounts have no cap.")])
print(18070); left(n,(r'2026',r'2027'))
if go: save(18070,n)
if go:
    pass
