"""Builds pipeline/queue.json: the ordered list of article topics the daily pipeline works through.
Only topics whose platforms have verified facts in src/data/facts/*.json can be written (the pipeline refuses to invent facts).
Keyword demand evidence comes from ../semantics/keywords_en.csv (and keywords_de.csv / keywords_ru.csv for local title keywords) when those files are present (not needed in CI).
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

def _load_kw(name):
    p = os.path.join(ROOT, '..', 'semantics', name)
    return list(csv.DictReader(open(p))) if os.path.exists(p) else []
KW_DE, KW_RU = _load_kw('keywords_de.csv'), _load_kw('keywords_ru.csv')

def _has_plat(k, pid):
    n = N[pid].lower(); k = k.lower()
    return n in k or pid.replace('-', ' ') in k or pid in k or n.replace(' ', '') in k.replace(' ', '')

def _fallback_kw(lang, typ, plats, keyword, cat):
    names = [N[p].lower() for p in plats]
    a = names[0] if names else 'platform'
    if lang == 'de':
        if typ == 'compare' and len(names) >= 2: return f'{names[0]} vs {names[1]}'
        if typ == 'alternatives': return f'{a} alternativen'
        if typ == 'review': return f'{a} test'
        k = keyword.lower()
        if 'cancel' in k: return f'{a} kündigen'
        if 'refund' in k: return f'{a} rückerstattung'
        if 'token' in k: return f'{a} token preise'
        if 'free' in k: return f'ist {a} kostenlos'
        if 'bank' in k or 'statement' in k: return f'{a} kontoauszug'
        if 'safe' in k: return {'ai': 'ki freundin sicherheit', 'cam': 'cam seiten sicherheit'}.get(cat, 'hookup seiten sicherheit')
        return f'{a} kosten'
    if typ == 'compare' and len(names) >= 2: return f'{names[0]} или {names[1]}'
    if typ == 'alternatives': return f'аналоги {a}'
    if typ == 'review': return f'обзор {a}'
    k = keyword.lower()
    if 'cancel' in k: return f'как отменить {a}'
    if 'refund' in k: return f'возврат {a}'
    if 'token' in k: return f'{a} цена токена'
    if 'free' in k: return f'{a} бесплатно'
    if 'bank' in k or 'statement' in k: return f'{a} в выписке'
    if 'safe' in k: return {'ai': 'ии девушка безопасность', 'cam': 'вебкам сайты безопасность'}.get(cat, 'сайты знакомств безопасность')
    return f'сколько стоит {a}'

# Accept a harvested query only when its wording matches the topic type; otherwise use a constructed local keyword.
_INTENT = {
    'compare': (' vs ', ' oder ', ' или ', 'что лучше'),
    'alternatives': ('alternativ', 'аналог', 'альтернатив', 'чем заменить', 'сайты как'),
    'review': (' test', ' erfahrung', 'review', 'обзор', 'отзыв'),
    'guide': None,
}
_GUIDE_INTENT = [
    ('cancel', ('kündig', 'cancel', 'отмен', 'отключ')),
    ('refund', ('rückerstatt', 'refund', 'erstatt', 'возврат')),
    ('token', ('token', 'токен')),
    ('safe', ('sicher', 'safe', 'безопас')),
    ('free', ('kostenlos', 'free', 'бесплатн')),
    ('statement', ('kontoauszug', 'statement', 'выписк')),
    ('pricing', ('kosten', 'preis', 'цена', 'сколько стоит', 'pricing', 'cost', 'tarif')),
]

def _pick_kw(rows, typ, plats, keyword, cat, lang):
    fb = _fallback_kw(lang, typ, plats, keyword, cat)
    if not rows: return fb
    cands = []
    for r in rows:
        k = r['keyword'].lower()
        if typ == 'compare':
            if not all(_has_plat(k, p) for p in plats[:2]): continue
        elif not _has_plat(k, plats[0]):
            continue
        if typ == 'guide':
            intent = None
            for key, words in _GUIDE_INTENT:
                if key in keyword.lower() or (key == 'pricing' and any(x in keyword.lower() for x in ('pric', 'cost', 'token'))):
                    intent = words; break
            if intent and not any(w in k for w in intent): continue
            if not intent: continue
        else:
            needles = _INTENT[typ]
            if needles and not any(n.strip() in k for n in needles): continue
        try: tier = int(r.get('est_volume_tier_1to5') or 0)
        except ValueError: tier = 0
        score = tier * 10 + (10 if r.get('core_set') == 'yes' else 0) - min(len(k), 40)
        if len(k) > 40: score -= 10
        cands.append((score, r['keyword']))
    if not cands: return fb
    cands.sort(key=lambda x: (-x[0], len(x[1])))
    return cands[0][1]

Q = []
def add(path, type_, plats, keyword, crumb, angle):
    t = kw.get(keyword.lower())
    cat = CAT[plats[0]] if plats else 'ai'
    Q.append({'path': path, 'type': type_, 'cat': cat, 'platforms': plats, 'keyword': keyword, 'crumb': crumb, 'angle': angle, 'volume_tier': t[0] if t else None,
              'de_keyword': _pick_kw(KW_DE, type_, plats, keyword, cat, 'de'),
              'ru_keyword': _pick_kw(KW_RU, type_, plats, keyword, cat, 'ru')})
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
# Hand-written pages (not auto-generated). Keep these out of the daily queue.
MANUAL_PAGES = {
    'compare/onlyfans-vs-fanvue',
    'compare/chaturbate-vs-livejasmin',
    'compare/candy-ai-vs-nomi',
}
seen = set(); out = []
for q in Q:
    if q['path'] in MANUAL_PAGES: continue
    if q['path'] not in seen: seen.add(q['path']); out.append(q)
# Topics with more verified facts first (thin topics produce padding and fail the fact guards; they come last and get written once more facts exist).
def nfacts(q): return sum(len(json.load(open(os.path.join(ROOT, 'src', 'data', 'facts', p + '.json')))['facts']) for p in q['platforms'])
out = [q for _, q in sorted(enumerate(out), key=lambda t: (nfacts(t[1]) < 18, t[0]))]
json.dump(out, open(os.path.join(ROOT, 'pipeline', 'queue.json'), 'w'), indent=1, ensure_ascii=False)
print(len(out), 'topics')
