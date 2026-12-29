import sys,re
from taxlib import *
def left(n,ks=(r'2026',)):
    for k in ks: print('  ',k,[re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',n[max(0,m.start()-80):m.start()+60])) for m in re.finditer(k,n)])
go=len(sys.argv)>1
# 19404
c=raw(19404)
n=yearshift(c,['alt="HSA vs. FSA: 2026 Illinois Comparison',"starting in 2026, an eligible Bronze","Starting in 2026, Bronze or Catastrophic plans"],[
 ("For 2026, HSA contribution limits are <strong>$4,400 for self-only coverage and $8,750 for family coverage</strong>; the health FSA salary-reduction limit is <strong>$3,400</strong>.","For 2027, HSA contribution limits are <strong>$4,500 for self-only coverage and $9,000 for family coverage</strong>; the health FSA salary-reduction limit is <strong>$3,500</strong>."),
 (">HSA vs. FSA: 2026 Illinois Comparison</p>",">HSA vs. FSA: 2026 Illinois Comparison (last year's limits; the 2027 limits are in the text)</p>"),
 ("<strong>$1,700 for self-only coverage or $3,400 for family coverage</strong>","<strong>$1,750 for self-only coverage or $3,500 for family coverage</strong>"),
 ("<strong>$8,500 for self-only coverage or $17,000 for family coverage</strong>","<strong>$8,700 for self-only coverage or $17,400 for family coverage</strong>"),
 ("<strong>2026 HSA contribution limits are $4,400 for self-only coverage and $8,750 for family coverage</strong>","<strong>2027 HSA contribution limits are $4,500 for self-only coverage and $9,000 for family coverage</strong>"),
 ("<strong>2026 plan years, the federal salary-reduction ceiling is $3,400</strong>","<strong>2027 plan years, the federal salary-reduction ceiling is $3,500</strong>"),
 ("a carryover of up to $680 for 2026","a carryover of up to $700 for 2027"),
 ("<strong>For 2026, HSA contribution limits are $4,400 for self-only coverage and $8,750 for family coverage.</strong> HDHP minimum deductibles are $1,700 and $3,400, respectively, and maximum HDHP out-of-pocket limits are $8,500 and $17,000.","<strong>For 2027, HSA contribution limits are $4,500 for self-only coverage and $9,000 for family coverage.</strong> HDHP minimum deductibles are $1,750 and $3,500, respectively, and maximum HDHP out-of-pocket limits are $8,700 and $17,400."),
])
print(19404); left(n,(r'2026',r'\$4,400|\$3,400|\$680|\$8,500|\$1,700'))
if go: save(19404,n,meta={'_yoast_wpseo_metadesc':"Compare HSA vs. FSA rules for Illinois buyers: 2027 contribution limits, taxes, access to funds, rollovers, eligibility and which account fits your plan."})
# 18537
c=raw(18537)
n=yearshift(c,[],[
 ("which stays well below the 2026 individual limit of $3,400 per employee","which stays well below the 2027 individual limit of $3,500 per employee"),
 ("2026 health FSA salary-reduction limit of <strong>$3,400</strong>","2027 health FSA salary-reduction limit of <strong>$3,500</strong>"),
 ("the health FSA salary-reduction limit is <strong>$3,400</strong> per employee, up from <strong>$3,300</strong> in 2025","the health FSA salary-reduction limit is <strong>$3,500</strong> per employee, up from <strong>$3,400</strong> in 2026"),
 ("A carryover of up to <strong>$680</strong> for unused 2026 health FSA funds","A carryover of up to <strong>$700</strong> for unused 2027 health FSA funds"),
])
print(18537); left(n,(r'2026',r'2025',r'\$3,400|\$680|\$3,300'))
if go: save(18537,n)
# 15106
c=raw(15106)
n=yearshift(c,[],[
 ("State employees receive additional contributions: $550 for individuals and $1,100 for families in 2027.","State employees in the Consumer Driven Health Plan receive additional contributions: $566.67 for individuals and $1,133.34 for families in fiscal year 2027."),
 ("Contribution Limits (2026)</a>","Contribution Limits (2027)</a>"),
 ("For fiscal year 2026, the contribution limits are:","For calendar year 2027, the contribution limits are:"),
 ("raising your total to $5,300 for individual coverage or $9,550 for family coverage","raising your total to $5,500 for individual coverage or $10,000 for family coverage"),
 ("For fiscal year 2026, the state contributes:","For fiscal year 2027 (July 1, 2026 through June 30, 2027), the state contributes:"),
 ("<li><strong>$550 for individual coverage</strong></li>","<li><strong>$566.67 for individual coverage</strong></li>"),
 ("<li><strong>$1,100 for family coverage</strong> </li>","<li><strong>$1,133.34 for family coverage</strong> </li>"),
 ("<th><strong>FY2026 Contribution Limits</strong></th>","<th><strong>FY2027 Contribution Limits</strong></th>"),
 ("<td>Employer</td> <td>$550</td> <td>$1,100</td>","<td>Employer</td> <td>$566.67</td> <td>$1,133.34</td>",2),
 ("<td>Employee</td> <td>$3,750</td> <td>$7,450</td>","<td>Employee</td> <td>$3,833.33</td> <td>$7,616.66</td>"),
 ("<td>Max IRS Allowed Contribution</td> <td>$4,500</td> <td>$9,000</td>","<td>Total (2026 IRS limit)</td> <td>$4,400</td> <td>$8,750</td>"),
 ("<td>Employee</td> <td>$4,750</td> <td>$8,450</td>","<td>Employee</td> <td>$4,833.33</td> <td>$8,616.66</td>"),
 ("<td>Max IRS Allowed Contribution</td> <td>$5,300</td> <td>$9,550</td>","<td>Total (2026 IRS limit)</td> <td>$5,400</td> <td>$9,750</td>"),
 ("<p>To receive these state contributions,","<p>The State's table is built on the 2026 federal limits. The 2027 federal limits are $4,500 and $9,000 ($5,500 and $10,000 at age 55 or older), so confirm the State's current maximums before setting 2027 deductions.</p> <p>To receive these state contributions,"),
 ("For the 2025 tax year, you have until April 15, 2026, to make contributions.","For the 2026 tax year, you have until April 15, 2027, to make contributions."),
])
print(15106); left(n,(r'2026',r'2025',r'\$550|\$1,100|\$5,300'))
if go: save(15106,n)
