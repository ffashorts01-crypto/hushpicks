"""Neutral SVG illustrations (charts and diagrams, no people) -> public/img/charts/.
Run after build_data.py. Every number comes from src/data/platforms.json or from facts cited on the page."""
import json, os, html
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
OUT=os.path.join(ROOT,"public","img","charts"); os.makedirs(OUT,exist_ok=True)
D=json.load(open(os.path.join(ROOT,"src","data","platforms.json")))
P={p["id"]:p for p in D["platforms"]}
CAT={"ai":"#3F3FA8","fan":"#0E7C7B","cam":"#8A3A7A","dating":"#A4540C"}
INK="#181B26"; MUTED="#5A6072"; LINE="#E6E1D8"; BG="#FFFFFF"; FONT="Inter,Arial,Helvetica,sans-serif"
e=html.escape
def svg(w,h,body,title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{e(title)}"><title>{e(title)}</title><rect width="{w}" height="{h}" rx="14" fill="{BG}"/><g font-family="{FONT}">{body}</g></svg>'
def write(name,s): open(os.path.join(OUT,name),"w").write(s)
def T(x,y,t,size=14,fill=INK,weight=400,anchor="start"): return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{e(str(t))}</text>'

LABELS=[(c["key"],c["label"],c["weight"]) for c in D["criteria"]]
def score_chart(pid):
    p=P[pid]; col=CAT[p["category"]]; w,h=720,330; x0,x1=230,640; b=[]
    b.append(T(24,38,f'{p["name"]}: score breakdown',20,INK,650))
    b.append(T(24,62,f'Overall {p["score"]:.1f} / 10 · {p["signals_met"]} of {p["signals_total"]} checklist items confirmed',13,MUTED))
    for i,(k,l,wt) in enumerate(LABELS):
        y=92+i*38; v=p["breakdown"][k]
        b.append(T(24,y+17,f'{l} ({wt}%)',14))
        b.append(f'<rect x="{x0}" y="{y+3}" width="{x1-x0}" height="18" rx="9" fill="#F1EEE8"/>')
        b.append(f'<rect x="{x0}" y="{y+3}" width="{(x1-x0)*v/10:.1f}" height="18" rx="9" fill="{col}"/>')
        b.append(T(x1+14,y+18,f'{v:.1f}',14,INK,650))
    b.append(T(24,h-14,'Scale 1–10 per criterion. Source: hushpicks.com/how-we-rate/ · facts checked '+p["checked"],11,MUTED))
    write(f"score-{pid}.svg",svg(w,h,"".join(b),f'{p["name"]} score breakdown: overall {p["score"]:.1f} out of 10'))

def versus(a,b_,name):
    A,B=P[a],P[b_]; w,h=720,360; x0,x1=230,600; b=[]
    b.append(T(24,38,f'{A["name"]} vs {B["name"]}: scores by criterion',20,INK,650))
    b.append(f'<rect x="24" y="52" width="12" height="12" rx="3" fill="{CAT[A["category"]]}"/>'+T(42,63,f'{A["name"]} {A["score"]:.1f}',13))
    b.append(f'<rect x="200" y="52" width="12" height="12" rx="3" fill="#C9A227"/>'+T(218,63,f'{B["name"]} {B["score"]:.1f}',13))
    for i,(k,l,wt) in enumerate(LABELS):
        y=84+i*42; va,vb=A["breakdown"][k],B["breakdown"][k]
        b.append(T(24,y+20,l,14))
        b.append(f'<rect x="{x0}" y="{y+4}" width="{(x1-x0)*va/10:.1f}" height="13" rx="6" fill="{CAT[A["category"]]}"/>'+T(x0+(x1-x0)*va/10+8,y+15,f'{va:.1f}',12,MUTED))
        b.append(f'<rect x="{x0}" y="{y+20}" width="{(x1-x0)*vb/10:.1f}" height="13" rx="6" fill="#C9A227"/>'+T(x0+(x1-x0)*vb/10+8,y+31,f'{vb:.1f}',12,MUTED))
    b.append(T(24,h-12,'Scale 1–10. Method: hushpicks.com/how-we-rate/',11,MUTED))
    write(name,svg(w,h,"".join(b),f'{A["name"]} {A["score"]:.1f} vs {B["name"]} {B["score"]:.1f}: score comparison by criterion'))

def bars(name,title,sub,items,unit="$",note="",color="#3F3FA8",maxv=None):
    w=720; h=110+len(items)*40+30; x0,x1=260,600; m=maxv or max(v for _,v in items); b=[T(24,38,title,20,INK,650),T(24,62,sub,13,MUTED)]
    for i,(l,v) in enumerate(items):
        y=84+i*40
        b.append(T(24,y+18,l,14))
        b.append(f'<rect x="{x0}" y="{y+4}" width="{max(2,(x1-x0)*v/m):.1f}" height="20" rx="6" fill="{color}"/>')
        b.append(T(x0+(x1-x0)*v/m+10,y+19,(unit+f'{v:,.2f}') if unit in "$€" else f'{v:g}{unit}',14,INK,650))
    if note: b.append(T(24,h-14,note,11,MUTED))
    write(name,svg(w,h,"".join(b),title+". "+sub))

def flow(name,title,steps,note="",color="#8A3A7A"):
    n=len(steps); w=720; bw=(w-48-(n-1)*28)/n
    def wrap(txt):
        out=[]; line=""
        for wd in txt.split():
            if line and len(line+" "+wd)*6.5>bw-24: out.append(line); line=wd
            else: line=(line+" "+wd).strip()
        return out+[line]
    W=[wrap(t) for _,t in steps]; bh=50+max(len(x) for x in W)*18+12; h=64+bh+44
    b=[T(24,38,title,20,INK,650)]
    for i,((head,txt),lines) in enumerate(zip(steps,W)):
        x=24+i*(bw+28); y=64
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{bw:.1f}" height="{bh}" rx="12" fill="#F7F4EE" stroke="{LINE}"/>')
        b.append(f'<circle cx="{x+22:.1f}" cy="{y+24}" r="13" fill="{color}"/>'+T(x+22,y+29,i+1,13,"#fff",700,"middle"))
        b.append(T(x+42,y+29,head,14,INK,650))
        for j,l in enumerate(lines): b.append(T(x+14,y+56+j*18,l,12.5,MUTED))
        if i<n-1: b.append(f'<path d="M{x+bw+5:.1f} {y+bh/2:.0f} l16 0 m-6 -6 l6 6 l-6 6" stroke="{MUTED}" stroke-width="2" fill="none"/>')
    if note: b.append(T(24,h-14,note,11,MUTED))
    write(name,svg(w,h,"".join(b),title+": "+"; ".join(f"{i+1}. {a} – {t}" for i,(a,t) in enumerate(steps))))

for pid in ["replika","onlyfans","fansly","ashley-madison","chaturbate","candy-ai","stripchat","fanvue","adultfriendfinder"]: score_chart(pid)
versus("stripchat","chaturbate","vs-stripchat-chaturbate.svg")
versus("ashley-madison","adultfriendfinder","vs-ashley-madison-adultfriendfinder.svg")

bars("onlyfans-price-limits.svg","OnlyFans: the price limits fans can run into","Creator-set subscriptions and platform caps, in USD (OnlyFans help center)",
 [("Lowest paid subscription / month",4.99),("Highest subscription / month",50),("Max tip, new users",100),("Max tip after 4 months",200),("Max bundle price",250),("Daily spend limit, new users",500)],
 note="Tax or a jurisdiction charge may be added on top where you live. Checked 29 Nov 2026.",color="#0E7C7B")
bars("candy-ai-prices.svg","Candy AI Premium: price per month by plan","As shown in EUR from Germany on 1 Jan 2027 (candy.ai/subscriptions)",
 [("12 months (per month)",3.99),("3 months (per month)",8.99),("1 month, first month",9.99),("1 month, after that",13.99)],unit="€",note="Per-month amounts as displayed. Prices can differ by country and currency.",color="#3F3FA8")
bars("replika-app-store-prices.svg","Replika: in-app price points in the US App Store","Apple lists the items but not which tier each belongs to",
 [("Monthly item",7.99),("Monthly item",14.99),("Annual item",49.99),("Annual item",69.99),("Replika Platinum",89.99)],note="Checked 1 Jan 2027 on apps.apple.com. Web and Android prices may differ.",color="#3F3FA8")
bars("ashley-madison-app-store-prices.svg","Ashley Madison: credit packages in the US App Store","Top in-app items as listed on 1 Jan 2027; credit amounts are not shown by Apple",
 [("50 Credit Promo",14.99),("Ashley Madison Preferred",32.99),("Introductory Package (lower)",71.99),("Introductory Package (higher)",84.99),("Premium Package (lower)",104.99),("Premium Package (higher)",120.99),("Elite Package (lowest)",149.99),("Elite Package (highest)",197.99),("Ultimate Package",249.99)],note="Same package names appear at several prices. Web prices are shown after sign-up.",color="#A4540C")
bars("character-ai-plans.svg","Character.AI plans in the US App Store","In-app items as listed, in USD; the free plan has unlimited messaging",
 [("Free plan",0),("Character.AI Lite (lower item)",2.49),("Character.AI Lite (higher item)",4.99),("Character.AI+ (lower item)",9.99),("Character.AI+ (higher item)",94.99)],note="Apple does not label billing periods. Checked 1 Jan 2027.",color="#3F3FA8")
flow("how-cam-tokens-work.svg","How paying on a cam site works",[("Watch free","Stripchat is free to watch; age checks apply in some countries."),("Buy tokens","Packages by card, crypto or other methods; prices vary by country."),("Spend","Tips, ticket shows, private or group shows."),("Problems?","Report fast: Stripchat needs refund requests within 48 hours.")],note="Based on Stripchat and Chaturbate help-center pages, checked 1 Jan 2027.")
flow("how-ashley-madison-credits-work.svg","How Ashley Madison credits work",[("Join free","Free daily Winks and Private Key requests; no free trial."),("Buy credits","Introductory 100-credit package for new members."),("Message","First message costs credits; follow-ups to the same member are free unless Priority."),("Top-up","Auto-Credit Top-Up refills at 12 credits unless you turn it off.")],note="From Ashley Madison's help center, checked 29 Nov 2026.",color="#A4540C")
flow("how-onlyfans-billing-works.svg","How an OnlyFans subscription is billed",[("Subscribe","Verified email and a payment card needed; free pages cost nothing."),("Pay in USD","Tax or a jurisdiction charge may be added and is shown first."),("Auto-renew","Renews unless switched off, a free trial, declined, or price rose."),("Cancel","Unsubscribe on Following; no refunds, access to period end.")],note="From the OnlyFans help center, checked 29 Nov 2026.",color="#0E7C7B")
print("charts:",sorted(os.listdir(OUT)))
