"""Builds pipeline/queue.json: the ordered list of article topics the weekly pipeline works through.
Only topics whose platforms have verified facts in src/data/facts/*.json can be written (the pipeline refuses to invent facts).
Keyword demand evidence comes from ../semantics/keywords_en.csv when that file is present (not needed in CI).
Add a topic: append to the lists below and re-run  python3 tools/build_queue.py ; existing pages are skipped automatically."""
import csv, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = {'candy-ai': 'Candy AI', 'replika': 'Replika', 'nomi': 'Nomi', 'kindroid': 'Kindroid', 'onlyfans': 'OnlyFans', 'fansly': 'Fansly', 'fanvue': 'Fanvue', 'loyalfans': 'LoyalFans',
     'stripchat': 'Stripchat', 'chaturbate': 'Chaturbate', 'livejasmin': 'LiveJasmin', 'ashley-madison': 'Ashley Madison', 'adultfriendfinder': 'AdultFriendFinder', 'feeld': 'Feeld'}
CAT = {'candy-ai': 'ai', 'replika': 'ai', 'nomi': 'ai', 'kindroid': 'ai', 'onlyfans': 'fan', 'fansly': 'fan', 'fanvue': 'fan', 'loyalfans': 'fan',
       'stripchat': 'cam', 'chaturbate': 'cam', 'livejasmin': 'cam', 'ashley-madison': 'dating', 'adultfriendfinder': 'dating', 'feeld': 'dating'}
kw = {}
f = os.path.join(ROOT, '..', 'semantics', 'keywords_en.csv')
if os.path.exists(f):
    for r in csv.DictReader(open(f)): kw[r['keyword'].lower()] = (r['est_volume_tier_1to5'], r['core_set'])
Q = []
def add(path, type_, plats, keyword, crumb, angle):
    t = kw.get(keyword.lower())
    Q.append({'path': path, 'type': type_, 'cat': CAT[plats[0]] if plats else 'ai', 'platforms': plats, 'keyword': keyword, 'crumb': crumb, 'angle': angle, 'volume_tier': t[0] if t else None})
def review(p): add(f'reviews/{p}', 'review', [p], f'{N[p].lower()} review', f'{N[p]} review', f'A review of {N[p]} for people deciding whether to pay: what it costs, what is free, how billing/cancellation/refunds work, privacy and who it suits. Use every relevant fact.')
def vs(a, b, slug=None): add(f'compare/{slug or a+"-vs-"+b}', 'compare', [a, b], f'{N[a].lower()} vs {N[b].lower()}', f'{N[a]} vs {N[b]}', f'Side-by-side comparison of {N[a]} and {N[b]}: price, free access, billing, refunds, privacy, who each suits. Say plainly when a fact exists for one platform but not the other ("not documented in the sources we checked").')
def alt(p): add(f'alternatives/{p}', 'alternatives', [p] + [q for q in CAT if CAT[q] == CAT[p] and q != p][:4], f'{N[p].lower()} alternatives', f'{N[p]} alternatives', f'Alternatives to {N[p]} within the same category: why people look elsewhere (only from facts) and which alternative fits which need. Compare on price, free access, refunds and privacy.')
def guide(slug, plats, keyword, crumb, angle): add(f'guides/{slug}', 'guide', plats, keyword, crumb, angle)
# order = priority
review('nomi'); review('kindroid'); vs('candy-ai', 'replika'); alt('replika'); review('feeld'); review('adultfriendfinder'); review('livejasmin')
vs('onlyfans', 'fanvue'); alt('fansly'); vs('chaturbate', 'livejasmin'); alt('chaturbate'); alt('ashley-madison'); alt('adultfriendfinder'); vs('feeld', 'ashley-madison')
guide('stripchat-token-prices', ['stripchat'], 'stripchat token prices', 'Stripchat token prices', 'How Stripchat tokens are priced and bought: what the sources say about token cost, packages, payment methods, refunds and what is free. Do not state a price unless a fact gives it.')
guide('are-ai-girlfriends-safe', ['candy-ai', 'replika', 'nomi', 'kindroid'], 'are ai girlfriends safe', 'Are AI girlfriend apps safe?', 'What to check before paying for an AI girlfriend app, using documented facts only: billing and statement names, cancellation, refunds, data deletion, export, privacy statements. Do not give medical, legal or psychological advice and do not declare any app "safe" or "unsafe".')
guide('are-cam-sites-safe', ['stripchat', 'chaturbate', 'livejasmin'], 'are cam sites safe', 'Are cam sites safe?', 'What to check before paying on a cam site, using documented facts only: statement descriptors, age verification, refunds, deactivation, two-factor authentication. Do not declare any site safe or unsafe.')
guide('are-hookup-sites-safe', ['ashley-madison', 'adultfriendfinder', 'feeld'], 'are hookup sites safe', 'Are hookup sites safe?', 'What to check before paying on a hookup site, using documented facts only: discreet billing, credits, refunds, deactivation/deletion, privacy statements. Do not declare any site safe or unsafe.')
vs('candy-ai', 'kindroid'); vs('candy-ai', 'nomi'); vs('replika', 'nomi'); vs('kindroid', 'nomi'); vs('replika', 'kindroid')
review('loyalfans'); alt('kindroid'); alt('nomi'); alt('stripchat'); alt('fanvue'); alt('feeld'); alt('livejasmin')
vs('fanvue', 'fansly'); vs('onlyfans', 'loyalfans'); vs('stripchat', 'livejasmin'); vs('feeld', 'adultfriendfinder')
guide('onlyfans-billing-privacy', ['onlyfans'], 'how does onlyfans appear on bank statement', 'OnlyFans on your bank statement', 'What appears on a bank statement for OnlyFans, how billing works and what privacy tools the sources document. Only documented facts.')
for p, kwd in [('candy-ai', 'candy ai cancel subscription'), ('replika', 'replika cancel subscription'), ('onlyfans', 'how to cancel onlyfans'), ('fanvue', 'fanvue cancel subscription'), ('nomi', 'nomi cancel subscription'), ('kindroid', 'kindroid cancel subscription')]:
    guide(f'how-to-cancel-{p}', [p], kwd, f'How to cancel {N[p]}', f'Step-by-step how to cancel {N[p]} (or leave it) exactly as the sources document, including renewal timing, what happens after cancelling and what is not refunded.')
for p, kwd in [('candy-ai', 'candy ai refund'), ('replika', 'replika refund'), ('onlyfans', 'onlyfans refund'), ('fansly', 'fansly refund'), ('stripchat', 'stripchat refund'), ('ashley-madison', 'ashley madison refund'), ('fanvue', 'fanvue refund')]:
    guide(f'{p}-refund-policy', [p], kwd, f'{N[p]} refund policy', f'What the sources say about refunds for {N[p]}: what is refundable, what is not, deadlines and how to ask, plus chargeback warnings if documented.')
for p, kwd in [('feeld', 'feeld pricing'), ('kindroid', 'kindroid pricing'), ('nomi', 'nomi pricing'), ('livejasmin', 'livejasmin pricing'), ('adultfriendfinder', 'adultfriendfinder cost'), ('chaturbate', 'chaturbate cost'), ('fanvue', 'fanvue pricing'), ('fansly', 'fansly pricing'), ('stripchat', 'stripchat pricing')]:
    guide(f'{p}-pricing', [p], kwd, f'{N[p]} pricing', f'What {N[p]} costs according to the sources: plans, in-app prices, memberships, tokens/credits, free access and what is not documented. Never state a price that is not in a fact.')
guide('is-onlyfans-free', ['onlyfans'], 'is onlyfans free', 'Is OnlyFans free?', 'Is OnlyFans free for fans: joining, free accounts/trials, subscription prices, tips, limits. Only documented facts.')
seen = set(); out = []
for q in Q:
    if q['path'] not in seen: seen.add(q['path']); out.append(q)
# Topics with more verified facts first (thin topics produce padding and fail the fact guards; they come last and get written once more facts exist).
def nfacts(q): return sum(len(json.load(open(os.path.join(ROOT, 'src', 'data', 'facts', p + '.json')))['facts']) for p in q['platforms'])
out = [q for _, q in sorted(enumerate(out), key=lambda t: (nfacts(t[1]) < 18, t[0]))]
json.dump(out, open(os.path.join(ROOT, 'pipeline', 'queue.json'), 'w'), indent=1, ensure_ascii=False)
print(len(out), 'topics')
