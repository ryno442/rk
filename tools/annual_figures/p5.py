import re,sys,traceback
from taxlib import apply,save,raw
DRY='--go' not in sys.argv
only=[int(x) for x in sys.argv[1:] if x.isdigit()]
fails=[]
def A(pid,reps,**kw):
    if only and pid not in only: return
    try: apply(pid,reps,dry=DRY,**kw)
    except AssertionError as e: fails.append(pid); print('!! FAIL',pid,e.args)
def R(pid,subs,show=None,**kw):
    """regex subs: (pattern, repl, count or 0=any>=1)"""
    if only and pid not in only: return
    try:
        c=raw(pid); n=c
        for pat,rep,cnt in subs:
            k=len(re.findall(pat,n)); assert (k==cnt if cnt else k>=1),(pat[:70],k)
            n=re.sub(pat,lambda m,rep=rep: m.expand(rep) if '\\g<' in rep else rep,n)
        if show:
            for m in re.finditer(show,n): print('     ~',pid,re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',n[max(0,m.start()-80):m.start()+80])))
        if DRY: print('== %d dry ok %d -> %d'%(pid,len(c),len(n)))
        else: save(pid,n,**kw)
    except AssertionError as e: fails.append(pid); print('!! FAIL',pid,e.args)

# ---- HSA / FSA
A(13926,[("In 2025, HDHP deductibles start at $1,600 for individuals and $3,200 for families.","In 2027, HDHP deductibles start at $1,750 for individuals and $3,500 for families."),
 ("For 2025, HSA contribution limits are as follows:","For 2027, HSA contribution limits are as follows:"),
 ("<li>$4,150 for individual coverage</li>","<li>$4,500 for individual coverage</li>"),("<li>$8,300 for family coverage</li>","<li>$9,000 for family coverage</li>"),
 ("(with deductibles of $1,600 or more)","(with deductibles of $1,750 or more in 2027)"),
 ("For 2025, you can make tax-free HSA contributions of up to $4,150 for individuals or $8,300 for families.","For 2027, you can make tax-free HSA contributions of up to $4,500 for individuals or $9,000 for families.")],show=r'2025|2024')
A(14069,[("<li>Individual coverage: $1,600 deductible, $7,500 out-of-pocket max.</li>","<li>Individual coverage (2027): $1,750 deductible, $8,700 out-of-pocket max.</li>"),
 ("<li>Family coverage: $3,200 deductible, $15,000 out-of-pocket max.</li>","<li>Family coverage (2027): $3,500 deductible, $17,400 out-of-pocket max.</li>"),
 ("it must meet these federal thresholds:","it must meet these federal thresholds for 2027:"),
 ("<td>$1,600</td> <td>$3,200</td>","<td>$1,750</td> <td>$3,500</td>"),("<td>$7,500</td> <td>$15,000</td>","<td>$8,700</td> <td>$17,400</td>"),
 ("The IRS sets annual contribution limits for HSAs:","The IRS sets annual contribution limits for HSAs. For 2027:"),
 ("</strong>: $4,150</li>","</strong>: $4,500</li>"),("</strong>: $8,300</li>","</strong>: $9,000</li>")],show=r'2025|2024|2026')
A(14887,[("though up to $660 may carry over","though up to $700 may carry over in 2027"),("FSAs allow up to $3,300 for unreimbursed medical expenses","FSAs allow up to $3,500 for unreimbursed medical expenses")],show=r'2025')
A(17815,[],meta={'_yoast_wpseo_metadesc':"Practical HSA guidance for small business owners: eligibility rules, 2027 contribution limits, employer contribution models, payroll setup and compliance."},show=r'2025') if False else None
A(16799,[("<strong>$4,300</strong> and family contributions of up to <strong>$8,550</strong> in 2026","<strong>$4,500</strong> and family contributions of up to <strong>$9,000</strong> in 2027")],show=r'2025|2026')
A(16476,[("In 2026, the contribution limits are set at $4,300 for individual coverage and $8,550 for family coverage","In 2027, the contribution limits are set at $4,500 for individual coverage and $9,000 for family coverage")],show=r'2025')
A(16431,[("For 2026, employees can contribute up to $4,400 individually or $8,750 for families to an HSA.","For 2027, employees can contribute up to $4,500 individually or $9,000 for families to an HSA."),
 ("$6,450 (individual) / $13,100 (family) for 2026","$6,700 (individual) / $13,550 (family) for 2027")],show=r'2025|2026')
A(14536,[("For 2025, the contribution limits are $4,300 for individuals and $8,550 for families","For 2027, the contribution limits are $4,500 for individuals and $9,000 for families")],show=r'2025')
A(15897,[("which allows up to $2,100 annually (as of 2025)","which allows up to $2,250 annually (for 2027)")],show=r'2025')

# ---- subsidies / FPL
F=[15960,21640,27320,33000,38680,44360,50040,55720]
rows=' '.join('<tr> <td>%d %s</td> <td>$%s</td> <td>$%s</td> </tr>'%(i+1,'person' if i==0 else 'people',format(v,','),format(v*4,',')) for i,v in enumerate(F))
ptab=('<table> <thead> <tr> <th>Income Level (% of FPL)</th> <th>Expected Premium Contribution (2027)</th> <th>Example: Individual</th> <th>Example: Family of 4</th> </tr> </thead> <tbody> '
 '<tr> <td>Less than 133%</td> <td>2.15%</td> <td>$29/month at $15,960</td> <td>$59/month at $33,000</td> </tr> '
 '<tr> <td>150%</td> <td>4.30%</td> <td>$86/month at $23,940</td> <td>$177/month at $49,500</td> </tr> '
 '<tr> <td>200%</td> <td>6.78%</td> <td>$180/month at $31,920</td> <td>$373/month at $66,000</td> </tr> '
 '<tr> <td>250%</td> <td>8.66%</td> <td>$288/month at $39,900</td> <td>$595/month at $82,500</td> </tr> '
 '<tr> <td>300% to 400%</td> <td>10.22%</td> <td>$408/month at $47,880</td> <td>$843/month at $99,000</td> </tr> '
 '<tr> <td>Above 400%</td> <td>No premium tax credit</td> <td>Full premium</td> <td>Full premium</td> </tr> </tbody> </table>')
R(14668,[(r'For 2025, that.s \$15,060 for one person or \$31,200 for a family of four\. Recent laws removed the upper income limit if premiums exceed 8\.5% of income\.',"For 2027 coverage, that is $15,960 to $63,840 for one person or $33,000 to $132,000 for a family of four. The temporary rule that removed the upper income limit expired at the end of 2025.",1),
 (r'The 2025 Federal Poverty Level guidelines for Illinois residents are as follows:',"The 2026 Federal Poverty Level guidelines, which are used for 2027 coverage, are as follows:",1),
 (r'<tr>\s*<td>1 person</td>[\s\S]*?<td>\$216,600</td>\s*</tr>',rows,1),
 (r'For 2025, families earning less than 150% of the FPL pay 0% of their income toward premiums\. Those earning 400% of the FPL or more may contribute up to 8\.5% of their annual income\.',"For 2027, households below 133% of the FPL pay 2.15% of their income toward the benchmark premium. The share rises to 10.22% at 300% to 400% of the FPL, and there is no premium tax credit above 400%.",1),
 (r'For 2025, employer coverage is considered unaffordable if your share of employee-only premiums exceeds 9\.02% of your household income\.',"For 2027, employer coverage is considered unaffordable if your share of employee-only premiums exceeds 10.22% of your household income.",1),
 (r'Since the family coverage exceeds 9\.02% of their income',"Since the family coverage exceeds 10.22% of their income",1),
 (r'ranging from 0% for those earning less than 150% of the Federal Poverty Level \(FPL\) to 8\.5% for those earning 400% or more',"ranging in 2027 from 2.15% for those earning less than 133% of the Federal Poverty Level (FPL) to 10.22% for those earning 300% to 400%",1),
 (r'earns \$30,120 annually, which is 200% of the FPL\. His expected contribution is 2% of his income, or \$602 annually \(\$50 per month\)\.',"earns $31,920 annually, which is 200% of the FPL. His expected contribution is 6.78% of his income, or about $2,164 annually ($180 per month).",1),
 (r'his APTC would be \$4,398 \(\$5,000 minus \$602\)',"his APTC would be $2,836 ($5,000 minus $2,164)",1),
 (r'<table[^>]*>\s*<thead>\s*<tr>\s*<th[^>]*>Income Level \(% of FPL\)</th>[\s\S]*?</table>',ptab,1),
 (r'Thanks to the (<a [^>]*>Inflation Reduction Act</a>), no one will pay more than 8\.5% of their household income for a benchmark plan, with this assistance extended through 2025\.',r"The \g<1> capped the cost of a benchmark plan at 8.5% of household income through 2025. That enhancement has expired, so for 2027 the cap is 10.22% and it applies only up to 400% of the FPL.",1)],show=r'2025|8\.5%|2024')
A(15859,[("For 2025, this means an individual earning up to <strong>$20,783</strong> or a family of four earning up to <strong>$43,056</strong> can qualify.","Under the 2026 guidelines, this means an individual earning up to <strong>$22,025</strong> or a family of four earning up to <strong>$45,540</strong> can qualify."),
 ("<td>$15,060-$60,240</td> <td>$31,200-$124,800</td>","<td>$15,960-$63,840</td> <td>$33,000-$132,000</td>"),
 ("For 2025, the ACA affordability threshold is set at <strong>9.02% of household income</strong>","For 2027, the ACA affordability threshold is set at <strong>10.22% of household income</strong>")],show=r'2025|2024')
A(15045,[("(roughly $15,060 to $60,240 for an individual in 2025)","(roughly $15,960 to $63,840 for an individual for 2027 coverage)"),("(about $20,783 for an individual in 2025)","(about $22,025 for an individual under the 2026 guidelines)")],show=r'2025|2024')
A(14038,[("For 2025 coverage, agents use current poverty level guidelines ($15,060 for individuals and $31,200 for a family of four)","For 2027 coverage, agents use the 2026 poverty level guidelines ($15,960 for individuals and $33,000 for a family of four)")],show=r'2025|2024')
R(14782,[(r'For 2025, 250% of the FPL translates to <strong>\$37,650 for an individual</strong> and <strong>\$64,550 for a family of three</strong>',"For 2027 coverage, 250% of the FPL translates to <strong>$39,900 for an individual</strong> and <strong>$68,300 for a family of three</strong>",1),
 (r'<td>\$15,060-\$22,590</td>\s*<td>\$25,820-\$38,730</td>','<td>$15,960-$23,940</td> <td>$27,320-$40,980</td>',1),
 (r'<td>\$22,591-\$30,120</td>\s*<td>\$38,731-\$51,640</td>','<td>$23,941-$31,920</td> <td>$40,981-$54,640</td>',1),
 (r'<td>\$30,121-\$37,650</td>\s*<td>\$51,641-\$64,550</td>','<td>$31,921-$39,900</td> <td>$54,641-$68,300</td>',1),
 (r'For 2025, the out-of-pocket limit',"For 2027, the out-of-pocket limit",1),
 (r'\$3,050','$4,000',0),(r'\$7,350','$9,600',0),(r'\$9,200','$12,000',0),(r'\$18,400','$24,000',0),(r'\$6,100','$8,000',0),(r'\$14,700','$19,200',0)],show=r'2025|2024')
R(14661,[(r'Key 2025 Cost Details','Key 2027 Cost Details',1),(r'For 2025, the maximum out-of-pocket cost','For 2027, the maximum out-of-pocket cost',1),
 (r' The Ambetter Bronze plan, for instance, matches the individual limit of \$9,200\.','',1),
 (r'By 2025, out-of-pocket maximums for standard Silver plans are capped at \$9,450 for individuals and \$18,900 for families','For 2027, out-of-pocket maximums for standard Silver plans are capped at $12,000 for individuals and $24,000 for families',1),
 (r'In 2024, Gold plans follow the standard out-of-pocket maximums: \$9,450 for individuals and \$18,900 for families','In 2027, Gold plans follow the standard out-of-pocket maximums: $12,000 for individuals and $24,000 for families',1),
 (r'In 2025, Platinum plans will follow','In 2027, Platinum plans follow',1),(r'the same 2025 out-of-pocket maximums','the same 2027 out-of-pocket maximums',1),
 (r'\$9,200','$12,000',0),(r'\$18,400','$24,000',0),(r'\$3,050','$4,000',0),(r'\$6,100','$8,000',0),(r'\$7,350','$9,600',0),(r'\$14,700','$19,200',0)],show=r'2025|\$9,450')
R(16953,[(r'in 2025 is \$9,200','in 2027 is $12,000',1),(r'<strong>\$9,200 for 2025</strong>','<strong>$12,000 for 2027</strong>',1),(r'\$0-\$9,200','$0-$12,000',1),(r'Capped at \$9,200','Capped at $12,000 (2027)',1)],show=r'\$9,200')
A(14890,[("in 2025, the individual out-of-pocket limit is set at <strong>$9,200</strong>","in 2027, the individual out-of-pocket limit is set at <strong>$12,000</strong>")],show=r'2025')
R(14636,[(r'For 2025, the maximum out-of-pocket limit is \$9,200 for individuals and \$18,400 for families','For 2027, the maximum out-of-pocket limit is $12,000 for individuals and $24,000 for families',1),(r'<td>\$9,200</td>','<td>$12,000 (2027)</td>',1)],show=r'2025|\$9,200')
A(14018,[("Capped at $21,200 for a family in 2026","Capped at $24,000 for a family in 2027")],show=r'\$21,200')

# ---- employer mandate
R(15883,[(r'For 2025, penalties include:','For 2027, penalties include:',1),(r'\$2,900-\$4,460','$3,780-$5,670',1),(r'\$3,860','$5,670',1),(r'\$2,900','$3,780',0),(r'\$4,460','$5,670',0),
 (r'9\.02% of household income \(for 2025\)','10.22% of household income (for 2027)',1),(r'For 2025, here','For 2027, here',1),(r'<th>2025 Amount</th>','<th>2027 Amount</th>',1),
 (r'9\.02% affordability threshold for 2025','10.22% affordability threshold for 2027',1)],show=r'2025|9\.02')

# ---- Medicare / tax
A(15021,[("(e.g., $14,600 for single filers in 2024)","(e.g., $16,600 for single filers in 2027)"),
 ("For the 2024 tax year, the standard deduction is set at $14,600 for single filers and $29,200 for married couples filing jointly.","For the 2027 tax year, the standard deduction is set at $16,600 for single filers and $33,200 for married couples filing jointly."),
 ("falls short of the $14,600 standard deduction","falls short of the $16,600 standard deduction")],show=r'2024|2025')
A(15891,[("if $185 per month is withheld over 12 months, you could include approximately $2,220 in your deduction","if the 2027 standard premium of $209.40 per month is withheld over 12 months, you could include approximately $2,512.80 in your deduction"),
 ("Standard Part B premiums typically range from $160 to $180 monthly, though amounts may vary each year.","The standard Part B premium changes each year."),
 ("if you pay a $185 Part B premium plus a $200 IRMAA surcharge (totaling $385 per month)","if you pay the $209.40 Part B premium plus an $83.70 IRMAA surcharge (totaling $293.10 per month in 2027)"),
 ("in 2025, the standard deduction is $15,000 for single filers and $30,000 for married couples filing jointly","in 2027, the standard deduction is $16,600 for single filers and $33,200 for married couples filing jointly")],show=r'2025|2024')
A(15803,[("which is $174.70 for most beneficiaries in 2024","which is $209.40 for most beneficiaries in 2027"),
 ("with the 2024 standard premium set at $174.70 per month, delaying enrollment by two years means a 20% penalty, an extra $34.94 each month or $419.28 annually, for life","with the 2027 standard premium set at $209.40 per month, delaying enrollment by two years means a 20% penalty, an extra $41.88 each month or $502.56 annually, for life"),
 ("($34.70 in 2024)","($38.99 in 2026; confirm the 2027 amount with Medicare)")],show=r'2024|2025')
A(14119,[("In 2024, the Part B premium for Original Medicare is $174.70 per month. Medicare Advantage plans, on average, add $18.50 to this premium.","In 2027, the Part B premium for Original Medicare is $209.40 per month. Medicare Advantage plans can add a plan premium on top of this, though many Illinois plans have a $0 plan premium."),
 ("<td>$174.70 (Part B) + optional Part D</td> <td>$174.70 (Part B) + avg. $18.50 premium</td>","<td>$209.40 (Part B, 2027) + optional Part D</td> <td>$209.40 (Part B, 2027) + any plan premium</td>"),
 ("Best Health Insurance Plans for Illinois Families in 2026</a>","Best Health Insurance Plans for Illinois Families in 2027</a>")],show=r'2024|2025')
irm=('<tbody> <tr> <td>$112,000 or less</td> <td>$224,000 or less</td> <td>$209.40</td> <td>$0.00</td> </tr> <tr> <td>$112,001-$141,000</td> <td>$224,001-$282,000</td> <td>$293.10</td> <td>$15.40</td> </tr> '
 '<tr> <td>$141,001-$177,000</td> <td>$282,001-$354,000</td> <td>$418.80</td> <td>$39.70</td> </tr> <tr> <td>$177,001-$212,000</td> <td>$354,001-$424,000</td> <td>$544.40</td> <td>$64.00</td> </tr> '
 '<tr> <td>$212,001 to under $500,000</td> <td>$424,001 to under $750,000</td> <td>$670.00</td> <td>$88.30</td> </tr> <tr> <td>$500,000 or more</td> <td>$750,000 or more</td> <td>$711.80</td> <td>$96.40</td> </tr> </tbody>')
R(14384,[(r'For example, 2025 premiums are calculated using your 2023 tax return\.','For example, 2027 premiums are calculated using your 2025 tax return.',1),
 (r'exceeds \$97,000 \(individual\) or \$194,000 \(joint\)','exceeds $112,000 (individual) or $224,000 (joint) in 2027',1),
 (r'For example, 2025 premiums will be based on your 2023 tax return\.','For example, 2027 premiums are based on your 2025 tax return.',1),
 (r'The standard Part B premium for 2025 is \$174\.70 per month\.','The standard Part B premium for 2027 is $209.40 per month.',1),
 (r'Here are the 2025 IRMAA brackets:','Here are the 2027 IRMAA brackets:',1),
 (r'<tbody>\s*<tr>\s*<td>[^<]*\$97,000</td>[\s\S]*?\$77\.90</td>\s*</tr>\s*</tbody>',irm,1),
 (r'would pay \$349\.40 per month for Part B, plus a \$32\.10 Part D surcharge\. This adds up to about \$2,481\.60 more each year compared to the standard rates\.','would each pay $293.10 per month for Part B, plus a $15.40 Part D surcharge. This adds up to about $1,189.20 more per person each year compared to the standard rates.',1)],show=r'2025|2023|2024|\$97,|\$194,')
A(13683,[("requires a standard monthly premium of $174.70 in 2024","requires a standard monthly premium of $209.40 in 2027"),("Best Health Insurance Plans for Illinois Families in 2026</a>","Best Health Insurance Plans for Illinois Families in 2027</a>")],show=r'2024|2025')
A(15835,[("Once you spend $2,000 out of pocket (as of 2025)","Once you spend $2,400 out of pocket (in 2027)")],show=r'2025|2024')
A(15103,[("($36.78 in 2025)","($38.99 in 2026; confirm the 2027 amount with Medicare)")],show=r'\$36')

# ---- calculators
num={'16100':'16600','32200':'33200','12400':'12800','50400':'52025','105700':'109125','201775':'208325','256225':'264550','640600':'661375','24800':'25600','100800':'104050','211400':'218250','403550':'416650','512450':'529100','768700':'793650','184500':'192300'}
for pid in (15841,15816):
    R(pid,[(r'\b%s\b'%a,b,1) for a,b in num.items()]+[(r'with 2026 federal brackets, standard deduction and Social Security wage base \(\$184,500\)','with 2027 federal brackets and standard deduction (Rev. Proc. 2026-35) and the 2027 Social Security wage base ($192,300)',1)],show=r'2026 federal|184')
print('FAILS:',fails)
if DRY: sys.exit()

A(13926,[("For 2025, individuals earning between $14,580 and $58,320 or families of four with incomes from $30,000 to $120,000 are eligible.","For 2027 coverage, individuals earning between $15,960 and $63,840 or families of four with incomes from $33,000 to $132,000 are eligible."),
 ("for 2025 coverage runs from <strong>November 1, 2024, to January 15, 2025</strong>","for 2027 coverage runs from <strong>November 1, 2026, to January 15, 2027</strong>")],show=r'2025|2024')
A(16431,[("For 2026, the maximum annual QSEHRA allowance is set at $6,450 for individuals and $13,100 for families, breaking down to about $537.50 and $1,091.67 per month","For 2027, the maximum annual QSEHRA allowance is set at $6,700 for individuals and $13,550 for families, breaking down to about $558.33 and $1,129.17 per month")],show=r'\$6,450')
A(15859,[("<th>Adult Threshold (2025)</th> <th>Family of 4 Threshold (2025)</th>","<th>Adult Threshold (2027 coverage)</th> <th>Family of 4 Threshold (2027 coverage)</th>"),("<td>Up to $1,732/month</td> <td>Up to $3,588/month</td>","<td>Up to $1,835/month</td> <td>Up to $3,795/month</td>")],show=r'2025')
A(14782,[("income tiers for 2025:","income tiers for 2027 coverage:")],show=r'tiers for')
A(14069,[("Best Health Insurance Plans for Illinois Families in 2026","Best Health Insurance Plans for Illinois Families in 2027")],show=r'2026')
A(17815,[],meta={'_yoast_wpseo_metadesc':"Practical HSA guidance for small business owners: eligibility rules, 2027 contribution limits, employer contribution models, payroll setup and compliance."},show=r'2025')
print('FAILS2:',fails)

