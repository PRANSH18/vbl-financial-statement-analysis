"""Recompute every quantitative claim. Flag mismatches."""
fails, notes = [], []

def chk(label, computed, stated, tol=0.06, unit=""):
    ok = abs(computed - stated) <= tol
    tag = "PASS" if ok else "**FAIL**"
    if not ok:
        fails.append((label, computed, stated))
    print(f"{tag:8} {label:52} computed={computed:>11,.3f}{unit}  stated={stated:>11,.3f}{unit}")

print("="*118); print("A. INCOME STATEMENT INTEGRITY"); print("="*118)
# CY : rev, opex, dep, oi, int, pbt, tax, pat
IS = {
 2023: dict(rev=16043, opex=12326, dep=681, oi=-5, fin=292, pbt=2739, pat=2102),
 2024: dict(rev=20008, opex=15193, dep=947, oi=48, fin=483, pbt=3433, pat=2634),
 2025: dict(rev=21685, opex=16616, dep=1216, oi=352, fin=196, pbt=4010, pat=3062),
}
for y,d in IS.items():
    d['ebitda'] = d['rev']-d['opex']
    d['ebit']   = d['ebitda']-d['dep']
    d['ebit_oi']= d['ebit']+d['oi']
    d['tax']    = d['pbt']-d['pat']
    chk(f"CY{y} PBT ties (EBITDA+OI-Fin-Dep)", d['ebitda']+d['oi']-d['fin']-d['dep'], d['pbt'], 1)

print()
for y in (2024,2025):
    p_=IS[y-1]; c=IS[y]
    for k,lab in [('rev','Revenue'),('ebitda','EBITDA'),('dep','Depreciation'),('pat','PAT'),('pbt','PBT')]:
        g=(c[k]/p_[k]-1)*100
        print(f"         CY{y} {lab:14} growth = {g:7.2f}%")
    print(f"         CY{y} EBIT           growth = {(c['ebit']/p_['ebit']-1)*100:7.2f}%")
    print()

chk("CY2025 EBIT change (Cr)", IS[2025]['ebit']-IS[2024]['ebit'], -14, 1)
chk("CY2025 revenue growth %", (21685/20008-1)*100, 8.4, 0.05)
chk("CY2025 EBITDA growth %", (5070/4815-1)*100, 5.3, 0.05)
chk("CY2025 dep growth %", (1216/947-1)*100, 28.4, 0.05)
chk("Dep growth / rev growth (x)", 28.41/8.38, 3.4, 0.05)
chk("CY2023 EBITDA growth %", (3717/2863-1)*100, 29.8, 0.06)

print(); print("="*118); print("B. COMMON-SIZE"); print("="*118)
for y in (2024,2025):
    d=IS[y]; r=d['rev']
    print(f"  CY{y}: EBITDA {d['ebitda']/r*100:6.2f}%  Dep {d['dep']/r*100:5.2f}%  EBIT {d['ebit']/r*100:6.2f}% "
          f" OI {d['oi']/r*100:5.2f}%  Fin {d['fin']/r*100:5.2f}%  PBT {d['pbt']/r*100:6.2f}% "
          f" Tax {d['tax']/r*100:5.2f}%  PAT {d['pat']/r*100:6.2f}%  ETR {d['tax']/d['pbt']*100:5.2f}%")
chk("EBIT margin compression (pp)", IS[2024]['ebit']/IS[2024]['rev']*100 - IS[2025]['ebit']/IS[2025]['rev']*100, 1.56, 0.02)
chk("Profit forgone at 156bps on CY25 rev (Cr)", 0.0156*21685, 338, 2)

print(); print("="*118); print("C. PROFIT BRIDGE"); print("="*118)
b = {'EBITDA': IS[2025]['ebitda']-IS[2024]['ebitda'],
     'Depreciation': -(IS[2025]['dep']-IS[2024]['dep']),
     'Other income': IS[2025]['oi']-IS[2024]['oi'],
     'Finance cost': -(IS[2025]['fin']-IS[2024]['fin'])}
tot = IS[2025]['pbt']-IS[2024]['pbt']
for k,v in b.items(): print(f"  {k:16} {v:+8.0f} Cr   ({v/tot*100:+6.1f}% of total)")
chk("Bridge sums to PBT change", sum(b.values()), tot, 1)
chk("Operating contribution (Cr)", b['EBITDA']+b['Depreciation'], -14, 1)
chk("Non-operating contribution (Cr)", b['Other income']+b['Finance cost'], 591, 1)
chk("Non-op as % of PBT change", (b['Other income']+b['Finance cost'])/tot*100, 102.4, 0.5)

print(); print("="*118); print("D. BALANCE SHEET / RETURNS"); print("="*118)
NW  = {2022:5215.5, 2023:7084.7, 2024:16739.6, 2025:19741.0}   # company reported
BOR = {2022:3884, 2023:5431, 2024:2826, 2025:2508}
TA  = {2023:15187, 2024:23124, 2025:25541}
NFA = {2023:8409, 2024:13402, 2025:16759}
TA[2022]=11618; NFA[2022]=6932

def avg(d,y): return (d[y-1]+d[y])/2
for y in (2024,2025):
    roe  = IS[y]['pat']/avg(NW,y)*100
    ce_c = NW[y]+BOR[y]; ce_p = NW[y-1]+BOR[y-1]
    roce = IS[y]['ebit_oi']/((ce_c+ce_p)/2)*100
    roa  = IS[y]['pat']/avg(TA,y)*100
    ato  = IS[y]['rev']/avg(TA,y)
    fato = IS[y]['rev']/avg(NFA,y)
    em   = avg(TA,y)/avg(NW,y)
    npm  = IS[y]['pat']/IS[y]['rev']
    print(f"  CY{y}: ROE {roe:6.2f}%  ROCE {roce:6.2f}%  ROA {roa:6.2f}%  ATO {ato:.4f}x  FATO {fato:.3f}x  EM {em:.4f}x  NPM {npm*100:6.2f}%")
    chk(f"CY{y} DuPont-3 identity", npm*ato*em*100, roe, 0.02)

roe24 = IS[2024]['pat']/avg(NW,2024)*100
roe25 = IS[2025]['pat']/avg(NW,2025)*100
chk("ROE CY2024", roe24, 22.11, 0.03); chk("ROE CY2025", roe25, 16.79, 0.03)
chk("ROE decline (pp)", roe24-roe25, 5.32, 0.03)
chk("FATO decline %", (1-(IS[2025]['rev']/avg(NFA,2025))/(IS[2024]['rev']/avg(NFA,2024)))*100, 21.6, 0.3)
chk("ATO decline %", (1-(IS[2025]['rev']/avg(TA,2025))/(IS[2024]['rev']/avg(TA,2024)))*100, 14.7, 0.3)

print(); print("  --- 5-step DuPont ---")
f={}
for y in (2024,2025):
    f[y]=dict(tax=IS[y]['pat']/IS[y]['pbt'], intb=IS[y]['pbt']/IS[y]['ebit_oi'],
              opm=IS[y]['ebit_oi']/IS[y]['rev'], ato=IS[y]['rev']/avg(TA,y), em=avg(TA,y)/avg(NW,y))
    v=f[y]; prod=v['tax']*v['intb']*v['opm']*v['ato']*v['em']*100
    print(f"  CY{y}: tax {v['tax']*100:6.2f}%  int {v['intb']*100:6.2f}%  opm {v['opm']*100:6.2f}%  ato {v['ato']:.4f}  em {v['em']:.4f}  -> ROE {prod:6.2f}%")
    chk(f"CY{y} DuPont-5 identity", prod, IS[y]['pat']/avg(NW,y)*100, 0.02)

print(); print("  --- ROE attribution, ORDER A (tax->int->opm->ato->em) ---")
order_a=['tax','intb','opm','ato','em']
cur=dict(f[2024]); running=roe24; effA={}
for k in order_a:
    prev=running; cur[k]=f[2025][k]
    running=cur['tax']*cur['intb']*cur['opm']*cur['ato']*cur['em']*100
    effA[k]=running-prev
    print(f"    {k:5} -> ROE {running:6.2f}%   effect {running-prev:+6.2f} pp")
chk("Order A effects sum to decline", sum(effA.values()), roe25-roe24, 0.03)

print("  --- ROE attribution, ORDER B (reversed: em->ato->opm->int->tax) ---")
cur=dict(f[2024]); running=roe24; effB={}
for k in ['em','ato','opm','intb','tax']:
    prev=running; cur[k]=f[2025][k]
    running=cur['tax']*cur['intb']*cur['opm']*cur['ato']*cur['em']*100
    effB[k]=running-prev
    print(f"    {k:5} -> ROE {running:6.2f}%   effect {running-prev:+6.2f} pp")
print("  ORDER-SENSITIVITY of the two dominant factors:")
for k in ['ato','em']:
    print(f"    {k}: OrderA {effA[k]:+.2f} pp vs OrderB {effB[k]:+.2f} pp  -> range {abs(effA[k]-effB[k]):.2f} pp")
notes.append("ROE attribution is order-dependent; ato and em remain the two dominant adverse factors under both orderings, "
             "but their individual magnitudes shift materially. Report as a range, not a point estimate.")

print(); print("="*118); print("E. WORKING CAPITAL - TWO INDEPENDENT ROUTES"); print("="*118)
dccc = 79-66
wc_route1 = dccc*(21685/365)
print(f"  Route 1 (cycle days x revenue/day): {dccc} x {21685/365:.2f} = {wc_route1:,.0f} Cr")
cfo25, tax_paid, ebitda25 = 3509, 754.8, 5070
wc_route2 = ebitda25 - tax_paid - cfo25
print(f"  Route 2 (EBITDA - cash tax - CFO):  {ebitda25} - {tax_paid} - {cfo25} = {wc_route2:,.1f} Cr")
print(f"  Divergence between independent routes: {abs(wc_route1-wc_route2):,.0f} Cr ({abs(wc_route1-wc_route2)/wc_route1*100:.1f}%)")
chk("WC drag routes converge within 6%", abs(wc_route1-wc_route2)/wc_route1*100, 4.4, 1.5, "%")
notes.append(f"Working capital drag corroborated by two independent methods: {wc_route1:,.0f} Cr (cycle) and "
             f"{wc_route2:,.0f} Cr (cash-flow residual). Convergence upgrades this from estimate to corroborated finding.")
rec25, rec24 = 21*(21685/365), 15*(20008/365)
print(f"  Implied receivables: CY24 {rec24:,.0f} Cr -> CY25 {rec25:,.0f} Cr  = {(rec25/rec24-1)*100:+.1f}%")
chk("Receivables growth vs revenue growth (x)", ((rec25/rec24-1)*100)/8.38, 6.2, 0.3, "x")

print(); print("="*118); print("F. CASH FLOW / EARNINGS QUALITY"); print("="*118)
CF={2023:dict(cfo=2391,fcf=-803),2024:dict(cfo=3381,fcf=-359),2025:dict(cfo=3509,fcf=797)}
for y in (2024,2025):
    c=CF[y]['cfo']
    print(f"  CY{y}: CFO/EBITDA {c/IS[y]['ebitda']*100:5.1f}%   CFO/PAT {c/IS[y]['pat']:.3f}x   "
          f"accrual ratio {(IS[y]['pat']-c)/avg(TA,y)*100:+5.2f}%   capex {c-CF[y]['fcf']:,.0f} Cr")
chk("CY2025 cash capex (Cr)", 3509-797, 2712, 1)
chk("CY2024 cash capex (Cr)", 3381+359, 3740, 1)
chk("Capex reduction %", (1-2712/3740)*100, 27.5, 0.2)
chk("FCF improvement (Cr)", 797-(-359), 1156, 1)
chk("  of which capex-driven (Cr)", 3740-2712, 1028, 1)
chk("  of which CFO-driven (Cr)", 3509-3381, 128, 1)
resid = ebitda25 - tax_paid - wc_route1 - cfo25
print(f"  CFO reconciliation residual: {resid:,.0f} Cr ({abs(resid)/cfo25*100:.2f}% of CFO)")

print(); print("="*118); print("G. SOLVENCY"); print("="*118)
for y in (2024,2025):
    print(f"  CY{y}: D/E {BOR[y]/NW[y]:.3f}x  D/EBITDA {BOR[y]/IS[y]['ebitda']:.3f}x  "
          f"IntCov(EBIT) {IS[y]['ebit']/IS[y]['fin']:.2f}x  IntCov(EBITDA) {IS[y]['ebitda']/IS[y]['fin']:.2f}x  "
          f"Equity/Assets {NW[y]/TA[y]*100:.1f}%")
chk("CY2025 interest coverage EBIT", 3854/196, 19.66, 0.03)
chk("Net debt / EBITDA CY2025", 25.6/5070, 0.005, 0.001)
print(f"  Debt headroom at 3.0x EBITDA : {3.0*5070-25.6:,.0f} Cr")
print(f"  Debt headroom at 1.5x EBITDA : {1.5*5070-25.6:,.0f} Cr  <-- rating-preserving")
notes.append("Debt headroom of ~15,000 Cr assumes 3.0x net debt/EBITDA, which no AAA issuer would run. "
             "A rating-preserving 1.5x gives ~7,580 Cr. Report the range, not the 3.0x figure alone.")

print(); print("="*118); print("H. UNIT ECONOMICS"); print("="*118)
v25 = 1213.0; v24 = v25/1.079
print(f"  Volume CY2024 (derived) = {v24:.1f} mn cases")
r25, r24 = 216853.8/v25, 200077/v24
print(f"  Realisation/case: CY24 {r24:.2f}  CY25 {r25:.2f}  = {(r25/r24-1)*100:+.2f}%")
chk("Implied realisation growth (residual method)", ((1.0838/1.079)-1)*100, (r25/r24-1)*100, 0.15, "%")
e25, e24 = 50700/v25, 48150/v24
print(f"  EBITDA/case:      CY24 {e24:.2f}  CY25 {e25:.2f}  = {(e25/e24-1)*100:+.2f}%")
p25, p24 = 30620/v25, 26343/v24
print(f"  PAT/case:         CY24 {p24:.2f}  CY25 {p25:.2f}  = {(p25/p24-1)*100:+.2f}%")
chk("PAT per case growth %", (p25/p24-1)*100, 7.7, 0.15, "%")
notes.append("Realisation per case is a BLENDED consolidated figure. International moved from ~20% to 33% of revenue, "
             "so the +0.4% is contaminated by geographic mix and is NOT a clean read on India pricing. "
             "A like-for-like India realisation requires the segment note.")

print(); print("="*118); print("I. EPS RECONCILIATION - the open item"); print("="*118)
for y,eps in [(2024,7.67),(2025,8.98)]:
    implied_sh = IS[y]['pat']/eps
    attr_at338 = eps*338
    print(f"  CY{y}: EPS {eps}  -> implied shares if no NCI = {implied_sh:.1f} Cr")
    print(f"          attributable PAT at 338 Cr shares    = {attr_at338:,.0f} Cr  => implied NCI {IS[y]['pat']-attr_at338:,.0f} Cr")
print(f"  Year-end share count from equity capital 676 Cr @ FV 2 = 338.0 Cr shares")
print(f"  PAT growth {(3062/2634-1)*100:.2f}%  vs EPS growth {(8.98/7.67-1)*100:.2f}%")
print("  >> QIP closed Nov-2024, so CY2024 weighted-average shares < 338 Cr. That should make EPS growth")
print("     SLOWER than PAT growth, not faster. The two candidate explanations (NCI swing vs share-count")
print("     convention) imply materially different NCI figures and CANNOT be separated without the")
print("     consolidated P&L attributable line and weighted-average share disclosure.")
fails.append(("EPS vs PAT growth reconciliation", 17.08, 16.25))
notes.append("EPS/PAT growth divergence is NOT explained by NCI on available evidence. Earlier assertion that NCI "
             "explains it was over-confident. Downgrade to an OPEN RECONCILIATION ITEM.")

print(); print("="*118); print("J. VALUATION"); print("="*118)
px, sh, nd = 541.0, 338.0, 25.6
mc = px*sh; ev = mc+nd
print(f"  Market cap {mc:,.0f} Cr   EV {ev:,.0f} Cr")
chk("P/E on CY2025 EPS 8.98", px/8.98, 60.2, 0.2)
chk("P/B on net worth 19,741", mc/19741, 9.26, 0.03)
chk("EV/EBITDA", ev/5070, 36.1, 0.2)
chk("EV/Sales", ev/21685, 8.43, 0.03)
chk("PEG on 16.2% growth", (px/8.98)/16.2, 3.72, 0.05)
print()
print("  Implied perpetual growth from justified P/B = (ROE - g)/(Ke - g):")
print(f"  {'ROE':>6} {'Ke':>6} {'implied g':>10} {'g/Ke':>7}  interpretation")
for roe_ in (0.168, 0.20, 0.22):
    for ke in (0.11, 0.12, 0.13, 0.14):
        pb = 9.26
        g = (pb*ke - roe_)/(pb-1)
        flag = "UNSTABLE (g approaches Ke)" if (ke-g) < 0.02 else "usable"
        print(f"  {roe_*100:5.1f}% {ke*100:5.1f}% {g*100:9.2f}% {g/ke:7.2f}  {flag}")
notes.append("Implied-growth point estimate of 11.4% was fragile. Across ROE 16.8-22% and Ke 11-14% the implied g "
             "spans roughly 9.9% to 13.4%, and the spread (Ke - g) is under 2pp in most cells, meaning the "
             "residual-income model is near-degenerate here. Present the GRID, not a single number.")

print(); print("="*118); print("K. VALUE-ADDED STATEMENT"); print("="*118)
EVD={2024:dict(gen=20008,emp=1885.0,opc=14327.2,cap=775.2,gov=597.5,csr=31.8,ret=2391.0),
     2025:dict(gen=21685,emp=2200.7,opc=15605.2,cap=676.9,gov=754.8,csr=46.5,ret=2401.3)}
for y,d in EVD.items():
    s=d['emp']+d['opc']+d['cap']+d['gov']+d['csr']+d['ret']
    chk(f"CY{y} EVD components sum to generated", s, d['gen'], 3)
chk("Employee cost growth %", (2200.7/1885.0-1)*100, 16.7, 0.06)
chk("Employee cost as % rev CY2025", 2200.7/21685*100, 10.15, 0.02)
chk("Employee cost bps increase", (2200.7/21685-1885.0/20008)*10000, 72.7, 1.0)
chk("Economic value retained growth %", (2401.3/2391.0-1)*100, 0.43, 0.02)
chk("Deferred tax implied (tax expense - cash tax)", 948-754.8, 193, 1)

print(); print("="*118); print("L. QUARTERLY"); print("="*118)
Q24=[4317,7197,4805,3689]; Q25=[5567,7017,4897,4204]
chk("Q24 sums to FY", sum(Q24), 20008, 1); chk("Q25 sums to FY", sum(Q25), 21685, 1)
for i,(a,b_) in enumerate(zip(Q24,Q25),1):
    print(f"  Q{i}: {a:,} -> {b_:,}  = {(b_/a-1)*100:+6.2f}%   share CY24 {a/20008*100:5.2f}%  CY25 {b_/21685*100:5.2f}%")
chk("Q2 share drop (pp)", 7197/20008*100-7017/21685*100, 3.61, 0.05)

print(); print("="*118); print("M. CAGR BASE SENSITIVITY"); print("="*118)
for lbl,base,yrs in [("Revenue 5y (CY2020 base)",6450,5),("Revenue 6y (CY2019 base)",7130,6)]:
    print(f"  {lbl:30} {((21685/base)**(1/yrs)-1)*100:6.2f}%")
for lbl,base,yrs in [("PAT 5y (CY2020 base)",357.3,5),("PAT 6y (CY2019 base)",472,6)]:
    print(f"  {lbl:30} {((3062/base)**(1/yrs)-1)*100:6.2f}%")

print(); print("="*118); print("N. DISPUTED STATUTORY DUES"); print("="*118)
dues=[("GST",424.19,41.26),("Central Excise",14.81,9.70),("Customs",481.87,9.70),
      ("VAT 2003",582.75,16.87),("VAT 2005",21.64,1.28),("VAT 2008",20.27,4.69),("Income tax",80.95,0.20)]
tg=sum(x[1] for x in dues); td=sum(x[2] for x in dues)
print(f"  Gross {tg:,.2f} Mn   Deposited {td:,.2f} Mn   = {td/tg*100:.1f}% deposited")
chk("Gross disputed dues (Mn)", tg, 1626, 6)
chk("Disputed as % of consolidated revenue", tg/10/21685*100, 0.75, 0.02, "%")

print(); print("="*118); print("AUDIT RESULT"); print("="*118)
print(f"  Checks failed: {len(fails)}")
for f_ in fails: print(f"    - {f_[0]}: computed {f_[1]} vs stated {f_[2]}")
print(f"\n  Logic findings requiring report changes: {len(notes)}")
for i,n in enumerate(notes,1): print(f"    {i}. {n}\n")
