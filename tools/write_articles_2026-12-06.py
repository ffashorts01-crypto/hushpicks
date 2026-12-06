#!/usr/bin/env python3
"""One-off (already applied; not idempotent, do not re-run): rewrites src/data/auto/alternatives__chaturbate.json (EN+DE+RU, adds Stripchat pick) and creates
src/data/auto/compare__stripchat-vs-livejasmin.json (EN+DE+RU). Facts are cited with [[platform.fact]] markers."""
import json, re
ROOT = 'src/data/auto/'

# ---------------------------------------------------------------- Chaturbate alternatives
f = ROOT + 'alternatives__chaturbate.json'
d = json.load(open(f, encoding='utf8'))
d['pick'] = 'stripchat'
d['title'] = 'Chaturbate Alternatives (2026): Stripchat & More'
d['description'] = 'Chaturbate alternatives compared: Stripchat and LiveJasmin on free access, tokens vs credits, refunds, billing names and privacy, from official help pages.'
d['h1'] = 'Chaturbate alternatives: price, privacy and free access compared (2026)'
d['lead'] = 'Looking for a Chaturbate alternative usually means a free way to browse, clearer refund rules or stronger privacy settings. This guide compares what Chaturbate, Stripchat and LiveJasmin document about price, billing, refunds and privacy, and says which fits which need.'
d['card'] = 'Stripchat, LiveJasmin and Chaturbate compared on cost, free access, refunds and account controls.'
d['checked'] = '2026-12-01'
short = {'h2': 'Short answer: which Chaturbate alternative fits you', 'body': [
 '- **Stripchat** is the closest match if you want to browse for free. It describes itself as free to use in any browser, with tokens optional.[[stripchat.free]] It also offers two-factor authentication,[[stripchat.twofa]] says card charges may show Paymentico or another payment provider rather than Stripchat,[[stripchat.descriptor]] and has a 48-hour refund window.[[stripchat.refund]] Our score is 7.8 out of 10; read the [Stripchat review](/reviews/stripchat/).',
 '- **LiveJasmin** suits you if you like per-second billing in private chat. Its Basic membership includes unlimited chat in the Free Chat area,[[livejasmin.basic]] and private chat is billed per second.[[livejasmin.persecond]] Our score is 6.4 out of 10.',
 '- **Staying with Chaturbate** makes sense if you want a published membership price and non-card payments. Supporter costs $19.95 a month,[[chaturbate.supporter]] and tokens can be bought by cryptocurrency, wire transfer, certified check or money order as well as card.[[chaturbate.pay]] Our score is 5.6 out of 10; read the [Chaturbate review](/reviews/chaturbate/).',
 '- **CamSoda** publishes an official token package list from 100 tokens for $9.99 to 3100 tokens for $249.99. The [token price calculator](/tools/token-calculator/) shows it next to Chaturbate and Stripchat.',
 'For direct comparisons, see [Stripchat vs Chaturbate](/compare/stripchat-vs-chaturbate/), [Chaturbate vs LiveJasmin](/compare/chaturbate-vs-livejasmin/) and [Stripchat vs LiveJasmin](/compare/stripchat-vs-livejasmin/). The full ranking is on [best cam sites](/best/cam-sites/).']}
d['sections'] = [short] + [s for s in d['sections'] if s['h2'] != short['h2']]
d['faq'] = [
 {'q': 'What is the best Chaturbate alternative?', 'a': 'It depends on what you want. Stripchat is the closest match for free browsing, with two-factor authentication and a 48-hour refund window.[[stripchat.free]][[stripchat.twofa]][[stripchat.refund]] LiveJasmin suits people who want per-second billing in private chat.[[livejasmin.persecond]] See the [Stripchat review](/reviews/stripchat/) for details.'},
] + d['faq']

DE = d['locales']['de']
DE.update({
 'keyword': 'chaturbate alternativen', 'crumb': 'Chaturbate Alternativen',
 'title': 'Chaturbate Alternativen 2026: Stripchat & Co. im Vergleich',
 'description': 'Chaturbate Alternativen im Vergleich: Stripchat und LiveJasmin bei kostenlosem Zugang, Tokens vs Credits, Erstattung, Buchungstext und Datenschutz.',
 'h1': 'Chaturbate Alternativen: Preis, Datenschutz und kostenloser Zugang im Vergleich (2026)',
 'lead': 'Wer eine Chaturbate Alternative sucht, will meist kostenlos stöbern, klarere Erstattungsregeln oder stärkere Datenschutz-Einstellungen. Dieser Ratgeber vergleicht, was Chaturbate, Stripchat und LiveJasmin zu Preis, Abrechnung, Erstattung und Datenschutz dokumentieren, und sagt, was zu welchem Bedarf passt.',
 'card': 'Stripchat, LiveJasmin und Chaturbate im Vergleich bei Kosten, kostenlosem Zugang, Erstattung und Kontoeinstellungen.',
})
DE['sections'] = [{'h2': 'Kurze Antwort: Welche Chaturbate Alternative passt zu dir?', 'body': [
 '- **Stripchat** ist die nächste Alternative, wenn du kostenlos stöbern willst. Es beschreibt sich als in jedem Browser kostenlos nutzbar, Tokens sind optional.[[stripchat.free]] Es bietet außerdem Zwei-Faktor-Authentifizierung,[[stripchat.twofa]] nennt als Buchungstext Paymentico oder einen anderen Zahlungsanbieter statt Stripchat[[stripchat.descriptor]] und hat ein 48-Stunden-Erstattungsfenster.[[stripchat.refund]] Unsere Bewertung: 7,8 von 10; lies den [Stripchat-Test](/reviews/stripchat/).',
 '- **LiveJasmin** passt, wenn du sekundengenaue Abrechnung im privaten Chat magst. Die Basic-Mitgliedschaft enthält unbegrenzten Chat im Bereich Free Chat,[[livejasmin.basic]] und der private Chat wird pro Sekunde abgerechnet.[[livejasmin.persecond]] Unsere Bewertung: 6,4 von 10.',
 '- **Bei Chaturbate bleiben** ist sinnvoll, wenn du einen veröffentlichten Mitgliedspreis und Zahlung ohne Karte willst. Supporter kostet 19,95 USD im Monat,[[chaturbate.supporter]] und Tokens lassen sich neben der Karte auch per Kryptowährung, Überweisung, zertifiziertem Scheck oder Zahlungsanweisung kaufen.[[chaturbate.pay]] Unsere Bewertung: 5,6 von 10; lies den [Chaturbate-Test](/reviews/chaturbate/).',
 '- **CamSoda** veröffentlicht eine offizielle Token-Paketliste von 100 Tokens für 9,99 USD bis 3100 Tokens für 249,99 USD. Der [Token-Rechner](/tools/token-calculator/) zeigt sie neben Chaturbate und Stripchat.',
 'Direkte Vergleiche: [Stripchat vs Chaturbate](/compare/stripchat-vs-chaturbate/), [Chaturbate vs LiveJasmin](/compare/chaturbate-vs-livejasmin/) und [Stripchat vs LiveJasmin](/compare/stripchat-vs-livejasmin/). Das ganze Ranking steht unter [beste Cam-Seiten](/best/cam-sites/).']}] + [s for s in DE['sections'] if not s['h2'].startswith('Kurze Antwort')]
fixes = {'anonymes Trinken,': 'anonymes Trinkgeld,', 'durch das Trinken der angeforderten Anzahl von Token bezahlt werden': 'durch ein Trinkgeld in Höhe der verlangten Tokenzahl bezahlt werden', 'Rechnungs-support': 'Abrechnungs-Support', 'Rechnungsfragen': 'Abrechnungsfragen', 'Rechnungsstreitigkeiten': 'Abrechnungsstreitigkeiten', 'Warum nach Chaturbate Alternativen suchen': 'Warum eine Chaturbate Alternative suchen'}
def fx(x):
    if isinstance(x, str):
        for a, b in fixes.items(): x = x.replace(a, b)
        return x
    if isinstance(x, list): return [fx(i) for i in x]
    if isinstance(x, dict): return {k: fx(v) for k, v in x.items()}
    return x
DE['sections'] = fx(DE['sections']); DE['faq'] = fx(DE['faq'])
DE['faq'] = [{'q': 'Was ist die beste Chaturbate Alternative?', 'a': 'Das hängt vom Bedarf ab. Stripchat ist die nächste Alternative zum kostenlosen Stöbern, mit Zwei-Faktor-Authentifizierung und 48-Stunden-Erstattungsfenster.[[stripchat.free]][[stripchat.twofa]][[stripchat.refund]] LiveJasmin passt, wenn du sekundengenaue Abrechnung im privaten Chat willst.[[livejasmin.persecond]] Details im [Stripchat-Test](/reviews/stripchat/).'}] + DE['faq']

RU = {
 'keyword': 'аналоги chaturbate', 'crumb': 'Аналоги Chaturbate',
 'title': 'Аналоги Chaturbate (2026): Stripchat и другие',
 'description': 'Аналоги Chaturbate: Stripchat и LiveJasmin по бесплатному доступу, токенам и кредитам, возвратам, названию в выписке и приватности — по официальной справке.',
 'h1': 'Аналоги Chaturbate: цена, приватность и бесплатный доступ (2026)',
 'lead': 'Аналог Chaturbate обычно ищут ради бесплатного просмотра, понятных правил возврата или более сильных настроек приватности. Здесь сравнивается, что Chaturbate, Stripchat и LiveJasmin документируют о цене, оплате, возвратах и приватности, и что подойдёт под какую задачу.',
 'card': 'Stripchat, LiveJasmin и Chaturbate: стоимость, бесплатный доступ, возвраты и настройки аккаунта.',
 'sections': [
  {'h2': 'Коротко: какой аналог Chaturbate вам подойдёт', 'body': [
   '- **Stripchat** — ближайший вариант, если хотите смотреть бесплатно. Он описывает себя как бесплатный в любом браузере, токены необязательны.[[stripchat.free]] Есть двухфакторная аутентификация,[[stripchat.twofa]] в выписке может быть Paymentico или другой платёжный провайдер вместо Stripchat[[stripchat.descriptor]] и действует 48-часовое окно для возврата.[[stripchat.refund]] Наша оценка — 7,8 из 10; см. [обзор Stripchat](/reviews/stripchat/).',
   '- **LiveJasmin** подойдёт, если вам нравится посекундная оплата в приватном чате. Базовое членство включает безлимитный чат в зоне Free Chat,[[livejasmin.basic]] а приватный чат оплачивается посекундно.[[livejasmin.persecond]] Наша оценка — 6,4 из 10.',
   '- **Остаться на Chaturbate** имеет смысл, если нужна опубликованная цена членства и оплата не только картой. Supporter стоит 19,95 USD в месяц,[[chaturbate.supporter]] а токены можно купить криптовалютой, банковским переводом, сертифицированным чеком или денежным переводом, а также картой.[[chaturbate.pay]] Наша оценка — 5,6 из 10; см. [обзор Chaturbate](/reviews/chaturbate/).',
   '- **CamSoda** публикует официальный список пакетов токенов: от 100 токенов за 9,99 USD до 3100 токенов за 249,99 USD. [Калькулятор токенов](/tools/token-calculator/) показывает его рядом с Chaturbate и Stripchat.',
   'Прямые сравнения: [Stripchat или Chaturbate](/compare/stripchat-vs-chaturbate/), [Chaturbate или LiveJasmin](/compare/chaturbate-vs-livejasmin/) и [Stripchat или LiveJasmin](/compare/stripchat-vs-livejasmin/). Весь рейтинг — на странице [лучшие вебкам-сайты](/best/cam-sites/).']},
  {'h2': 'Цены и способы оплаты', 'body': [
   'Chaturbate продаёт токены за Visa, Mastercard, Discover, криптовалюту, банковский перевод или сертифицированный чек.[[chaturbate.pay]] Для перевода минимум 250 USD, зачисление по 0,08 USD за токен.[[chaturbate.pay]] В зависимости от региона НДС может уже входить в показанную цену токенов.[[chaturbate.vat]] Stripchat показывает цены токенов после нажатия плюса и отмечает, что у больших пакетов выше скидка.[[stripchat.cost]] Способы оплаты на Stripchat зависят от страны: карты, PayPal, paysafecard, Alipay/UPI, Sofort, мобильный платёж, подарочные карты или криптовалюта.[[stripchat.paymethods]]',
   'LiveJasmin работает на кредитах: покупка минимум 27,99 кредита даёт статус Premium.[[livejasmin.premium]] В приватном чате LiveJasmin оплата посекундная.[[livejasmin.persecond]] SmartBuy может автоматически докупать кредиты, когда баланс падает до 7, с пакетом по умолчанию 27,99.[[livejasmin.smartbuy]] Функцию можно отключить в настройках.[[livejasmin.smartbuy]]']},
  {'h2': 'Возвраты и спорные списания', 'body': [
   'Правила возврата заметно различаются. У Chaturbate вопросы по оплате и возвраты идут на телефон линии биллинга, а возвраты, связанные с общением с ведущим, оформляются тикетом.[[chaturbate.refund]] Чаевые на Chaturbate добровольные.[[chaturbate.refund]] Stripchat требует, чтобы запрос на возврат поступил в течение 48 часов после спорного события.[[stripchat.refund]] Private-шоу дольше 5 минут на Stripchat полностью не возвращаются, а чаевые возвращают только если была явная договорённость о запросе и сумме.[[stripchat.refund]] На Spy-шоу политика возврата Stripchat не распространяется.[[stripchat.tiprefund]]',
   'Транзакции LiveJasmin отображаются как JWSbill.com или CCbill.com в зависимости от платёжного провайдера.[[livejasmin.descriptor]] У Pro Membership есть 30-дневный бесплатный пробный период, после которого списание идёт каждые 30 дней, пока его не отменить.[[livejasmin.pro]] Отменить можно в любой момент.[[livejasmin.pro]]']},
  {'h2': 'Приватность и управление аккаунтом', 'body': [
   'Аккаунт Chaturbate можно отключить по ссылке на главной, но аккаунты, отключённые больше 120 дней, реактивировать нельзя.[[chaturbate.deactivate]] Членством Supporter управляют в My Profile > Memberships, письмо подтверждает дату окончания.[[chaturbate.cancel]] Членство в фан-клубе тоже отменяется в My Profile > Memberships.[[chaturbate.fanclub]]',
   'Stripchat позволяет деактивировать аккаунт в Settings and Privacy; полное удаление — отдельная процедура.[[stripchat.deactivate]] Для аккаунтов доступна двухфакторная аутентификация.[[stripchat.twofa]] Списания с карты на Stripchat могут отображаться как Paymentico или другой платёжный провайдер, а не как название сайта.[[stripchat.descriptor]] LiveJasmin позволяет удалить данные в Privacy Settings через «Forget My Data».[[livejasmin.forget]] Купленные премиум-фото и видео на LiveJasmin остаются доступны 90 дней.[[livejasmin.content]]']},
  {'h2': 'Функции и удобство', 'body': [
   'Членство Chaturbate Supporter добавляет интерфейс без рекламы, личные сообщения, анонимные чаевые, превью комнат и разовый бонус 200 токенов.[[chaturbate.supporter]] Некоторые ведущие Chaturbate продают билеты на шоу, которые оплачиваются чаевыми на запрошенное число токенов.[[chaturbate.tickets]] После начала шоу его не видят те, у кого нет билета.[[chaturbate.tickets]] Сайт работает на мобильных устройствах: можно смотреть, слышать звук, оставлять чаевые и писать в чат.[[chaturbate.mobile]]',
   'Членство Stripchat Ultimate добавляет режим невидимости, анонимные чаевые, безлимитные личные сообщения и превью трансляций, но не включает токены.[[stripchat.ultimate]] Его можно оформить на месяц или на год, в годовом 2 месяца в подарок.[[stripchat.ultimate]] Stripchat также показывает VR-трансляции в браузере гарнитуры и рекомендует устройства вроде Meta Quest и Apple Vision Pro.[[stripchat.vr]] Каждый час 50 бесплатных токенов разыгрывают среди 10 пользователей с подтверждённой почтой, которые присоединились к раздаче; приз нужно забрать за 10 минут.[[stripchat.giveaway]]']},
 ],
 'faq': [
  {'q': 'Какой аналог Chaturbate лучший?', 'a': 'Зависит от задачи. Stripchat — ближайший вариант для бесплатного просмотра, с двухфакторной аутентификацией и 48-часовым окном возврата.[[stripchat.free]][[stripchat.twofa]][[stripchat.refund]] LiveJasmin подойдёт тем, кому нужна посекундная оплата в приватном чате.[[livejasmin.persecond]] Подробности — в [обзоре Stripchat](/reviews/stripchat/).'},
  {'q': 'Можно ли смотреть Chaturbate бесплатно?', 'a': 'Справка Chaturbate не подтверждает бесплатный просмотр, зато есть членство Supporter за 19,95 USD в месяц.[[chaturbate.supporter]] Stripchat прямо пишет, что бесплатен в любом браузере.[[stripchat.free]] У LiveJasmin базовое членство включает безлимитный чат в зоне Free Chat.[[livejasmin.basic]]'},
  {'q': 'Как вернуть деньги на Chaturbate?', 'a': 'Вопросы по оплате и возвраты Chaturbate идут на телефон линии биллинга, а возвраты, связанные с общением с ведущим, оформляются тикетом.[[chaturbate.refund]] Чаевые добровольные, и обычно их не возвращают.[[chaturbate.refund]]'},
  {'q': 'Какой сайт лучше по настройкам приватности?', 'a': 'Stripchat предлагает двухфакторную аутентификацию и деактивацию аккаунта в настройках.[[stripchat.twofa]][[stripchat.deactivate]] LiveJasmin позволяет удалить данные в настройках приватности.[[livejasmin.forget]] Chaturbate позволяет отключить аккаунт, но отключённые больше 120 дней аккаунты реактивировать нельзя.[[chaturbate.deactivate]]'},
  {'q': 'Нужна ли на этих сайтах проверка возраста?', 'a': 'Посетителей из Германии просят подтвердить возраст на Chaturbate (скан лица или AgeKey).[[chaturbate.av]] LiveJasmin тоже сообщает посетителям из Германии, что закон требует проверки возраста.[[livejasmin.av]] Stripchat проверяет возраст там, где этого требует местный закон, через селфи на видео или документ.[[stripchat.av]]'},
 ]}
d['locales']['ru'] = RU
json.dump(d, open(f, 'w', encoding='utf8'), indent=2, ensure_ascii=False); open(f, 'a').write('\n')

# ---------------------------------------------------------------- Stripchat vs LiveJasmin
S, L = 'stripchat', 'livejasmin'
en = {
 'path': 'compare/stripchat-vs-livejasmin', 'type': 'compare', 'cat': 'cam', 'platforms': [S, L], 'pick': S,
 'published': '2026-12-06', 'checked': '2026-12-01', 'keyword': 'stripchat vs livejasmin', 'crumb': 'Stripchat vs LiveJasmin',
 'title': 'Stripchat vs LiveJasmin (2026): Tokens, Credits, Privacy',
 'description': 'Stripchat vs LiveJasmin from official help pages: free access, tokens vs credits, per-second billing, refunds, billing names, privacy and age checks.',
 'h1': 'Stripchat vs LiveJasmin: tokens vs credits, refunds and privacy compared (2026)',
 'lead': 'Stripchat runs on tokens and is free to browse; LiveJasmin runs on credits and bills private chat per second. This page sets out what each documents about price, billing, refunds and privacy, so you can see which suits you before you pay.',
 'card': 'Tokens vs credits, free access, refunds, billing names and privacy for Stripchat and LiveJasmin.',
 'sections': [
  {'h2': 'Short answer', 'body': [
   '- **Pick Stripchat** if you want to browse for free, use two-factor authentication and have a clear refund window. It describes itself as free to use in any browser, with tokens optional,[[stripchat.free]] offers two-factor authentication[[stripchat.twofa]] and asks for refund requests within 48 hours.[[stripchat.refund]] Our score is 7.8 out of 10.',
   '- **Pick LiveJasmin** if per-second billing in private chat appeals to you. Basic membership includes unlimited chat in the Free Chat area,[[livejasmin.basic]] and private chat is billed per second.[[livejasmin.persecond]] Our score is 6.4 out of 10.',
   'Read the full [Stripchat review](/reviews/stripchat/), the [Chaturbate vs LiveJasmin](/compare/chaturbate-vs-livejasmin/) comparison or the [best cam sites](/best/cam-sites/) ranking.']},
  {'h2': 'Tokens versus credits', 'body': [
   'Stripchat tokens pay for tips and for Private, Exclusive Private, Spy and Group shows and model albums.[[stripchat.tokens]] Token packages and prices depend on country and payment method and are shown after you click the plus button; bigger packages carry bigger discounts.[[stripchat.cost]]',
   'LiveJasmin uses credits. Buying at least 27.99 credits makes you a Premium member with private chat, offline messages and Surprises.[[livejasmin.premium]] Private chat uses per-second billing.[[livejasmin.persecond]] SmartBuy can automatically top up credits when your balance falls to 7 credits, with a default package of 27.99; you can switch it off in settings.[[livejasmin.smartbuy]]']},
  {'h2': 'Memberships and extras', 'body': [
   'Stripchat Ultimate adds invisible mode, anonymous tips, unlimited private messages and stream previews. It can be monthly or annual, with 2 free months on the annual plan, and does not include tokens.[[stripchat.ultimate]] Every hour, 50 free tokens go to 10 users with a verified email who join the giveaway, and prizes must be claimed within 10 minutes.[[stripchat.giveaway]] Stripchat also streams in VR in a headset browser.[[stripchat.vr]]',
   'LiveJasmin Pro Membership has a 30-day free trial and is then charged every 30 days unless cancelled; it can be cancelled at any time.[[livejasmin.pro]] Purchased premium photos and videos stay accessible for 90 days.[[livejasmin.content]]']},
  {'h2': 'Billing, refunds and your statement', 'body': [
   'Stripchat requires refund requests within 48 hours of the disputed event, and Private shows over 5 minutes are not fully refundable.[[stripchat.refund]] Tips are refunded only if there was a clear agreement, and Spy shows are not covered.[[stripchat.tiprefund]] Card charges may appear under Paymentico or another payment provider.[[stripchat.descriptor]]',
   'LiveJasmin transactions appear as JWSbill.com or CCbill.com depending on the payment provider.[[livejasmin.descriptor]] We did not find a LiveJasmin refund policy in the sources we checked, so ask support before buying a large package.']},
  {'h2': 'Privacy and age checks', 'body': [
   'Stripchat offers two-factor authentication for user accounts[[stripchat.twofa]] and lets you deactivate your account in Settings and Privacy; permanent deletion is a separate process.[[stripchat.deactivate]] Where local law requires it, explicit content stays blurred until you verify your age, and Stripchat says it receives only the pass result.[[stripchat.av]]',
   'LiveJasmin members can delete their data via Privacy Settings and "Forget My Data".[[livejasmin.forget]] Visitors from Germany are told that local law requires age verification.[[livejasmin.av]]']},
 ],
 'faq': [
  {'q': 'Is Stripchat or LiveJasmin free?', 'a': 'Stripchat describes itself as free to use in any browser, with tokens optional.[[stripchat.free]] LiveJasmin\'s Basic membership includes unlimited chat in the Free Chat area; private chat needs credits.[[livejasmin.basic]][[livejasmin.persecond]]'},
  {'q': 'Which is cheaper, Stripchat or LiveJasmin?', 'a': 'Neither publishes one simple price list. Stripchat shows packages inside your account and prices vary by country and payment method.[[stripchat.cost]] LiveJasmin Premium starts with a purchase of at least 27.99 credits, and private chat is billed per second.[[livejasmin.premium]][[livejasmin.persecond]] Compare the prices shown in your own account.'},
  {'q': 'Which has the better refund policy?', 'a': 'Stripchat documents a 48-hour request window and limits for long Private shows, Spy shows and tips.[[stripchat.refund]][[stripchat.tiprefund]] We did not find a LiveJasmin refund policy in the sources we checked.'},
  {'q': 'What will my statement show?', 'a': 'Stripchat charges may show Paymentico or another payment provider.[[stripchat.descriptor]] LiveJasmin shows JWSbill.com or CCbill.com depending on the provider.[[livejasmin.descriptor]]'},
 ],
 'cta': [S, L], 'model': 'hushpicks-editorial', 'generated': '2026-12-06T19:00:00.000Z',
}
de = {
 'keyword': 'stripchat vs livejasmin', 'crumb': 'Stripchat vs LiveJasmin',
 'title': 'Stripchat vs LiveJasmin 2026: Tokens, Credits, Datenschutz',
 'description': 'Stripchat vs LiveJasmin aus offiziellen Hilfeseiten: Gratis-Zugang, Tokens vs Credits, Abrechnung pro Sekunde, Erstattung, Buchungstext, Datenschutz.',
 'h1': 'Stripchat vs LiveJasmin: Tokens vs Credits, Erstattung und Datenschutz im Vergleich (2026)',
 'lead': 'Stripchat arbeitet mit Tokens und ist kostenlos zum Stöbern; LiveJasmin arbeitet mit Credits und rechnet den privaten Chat sekundengenau ab. Diese Seite zeigt, was beide zu Preis, Abrechnung, Erstattung und Datenschutz dokumentieren, damit du vor dem Bezahlen siehst, was zu dir passt.',
 'card': 'Tokens vs Credits, Gratis-Zugang, Erstattung, Buchungstexte und Datenschutz bei Stripchat und LiveJasmin.',
 'sections': [
  {'h2': 'Kurze Antwort', 'body': [
   '- **Stripchat**, wenn du kostenlos stöbern, Zwei-Faktor-Authentifizierung nutzen und ein klares Erstattungsfenster willst. Es beschreibt sich als in jedem Browser kostenlos nutzbar, Tokens sind optional,[[stripchat.free]] bietet Zwei-Faktor-Authentifizierung[[stripchat.twofa]] und verlangt Erstattungsanträge innerhalb von 48 Stunden.[[stripchat.refund]] Unsere Bewertung: 7,8 von 10.',
   '- **LiveJasmin**, wenn dir sekundengenaue Abrechnung im privaten Chat zusagt. Die Basic-Mitgliedschaft enthält unbegrenzten Chat im Bereich Free Chat,[[livejasmin.basic]] und der private Chat wird pro Sekunde abgerechnet.[[livejasmin.persecond]] Unsere Bewertung: 6,4 von 10.',
   'Lies den ganzen [Stripchat-Test](/reviews/stripchat/), den Vergleich [Chaturbate vs LiveJasmin](/compare/chaturbate-vs-livejasmin/) oder das Ranking [beste Cam-Seiten](/best/cam-sites/).']},
  {'h2': 'Tokens oder Credits', 'body': [
   'Stripchat-Tokens bezahlen Trinkgelder sowie Private, Exclusive Private, Spy und Group Shows und Model-Alben.[[stripchat.tokens]] Token-Pakete und Preise hängen von Land und Zahlungsmethode ab und erscheinen nach einem Klick auf das Plus; größere Pakete haben höhere Rabatte.[[stripchat.cost]]',
   'LiveJasmin nutzt Credits. Der Kauf von mindestens 27,99 Credits macht dich zum Premium-Mitglied mit privatem Chat, Offline-Nachrichten und Surprises.[[livejasmin.premium]] Der private Chat wird pro Sekunde abgerechnet.[[livejasmin.persecond]] SmartBuy kann Credits automatisch aufladen, wenn das Guthaben auf 7 Credits fällt, standardmäßig mit einem Paket von 27,99; in den Einstellungen lässt es sich ausschalten.[[livejasmin.smartbuy]]']},
  {'h2': 'Mitgliedschaften und Extras', 'body': [
   'Stripchat Ultimate fügt Unsichtbar-Modus, anonyme Trinkgelder, unbegrenzte private Nachrichten und Stream-Vorschauen hinzu. Es gibt sie monatlich oder jährlich, im Jahresplan mit 2 Gratismonaten, und sie enthält keine Tokens.[[stripchat.ultimate]] Jede Stunde gehen 50 Gratis-Tokens an 10 Nutzer mit bestätigter E-Mail, die am Gewinnspiel teilnehmen; Preise müssen innerhalb von 10 Minuten abgeholt werden.[[stripchat.giveaway]] Stripchat streamt außerdem in VR im Browser des Headsets.[[stripchat.vr]]',
   'Die LiveJasmin Pro Membership hat eine 30-tägige Gratis-Testphase und wird danach alle 30 Tage berechnet, sofern sie nicht gekündigt wird; sie lässt sich jederzeit kündigen.[[livejasmin.pro]] Gekaufte Premium-Fotos und -Videos bleiben 90 Tage zugänglich.[[livejasmin.content]]']},
  {'h2': 'Abrechnung, Erstattung und Kontoauszug', 'body': [
   'Stripchat verlangt Erstattungsanträge innerhalb von 48 Stunden nach dem strittigen Ereignis, und Private Shows über 5 Minuten sind nicht voll erstattbar.[[stripchat.refund]] Trinkgelder werden nur bei klarer Vereinbarung erstattet, Spy Shows sind nicht abgedeckt.[[stripchat.tiprefund]] Kartenbelastungen können unter Paymentico oder einem anderen Zahlungsanbieter erscheinen.[[stripchat.descriptor]]',
   'LiveJasmin-Transaktionen erscheinen je nach Zahlungsanbieter als JWSbill.com oder CCbill.com.[[livejasmin.descriptor]] Eine LiveJasmin-Erstattungsrichtlinie haben wir in den geprüften Quellen nicht gefunden; frag also vor einem großen Paket beim Support nach.']},
  {'h2': 'Datenschutz und Altersprüfung', 'body': [
   'Stripchat bietet Zwei-Faktor-Authentifizierung für Nutzerkonten[[stripchat.twofa]] und lässt dich dein Konto in „Einstellungen und Datenschutz“ deaktivieren; die endgültige Löschung ist ein separater Prozess.[[stripchat.deactivate]] Wo das lokale Recht es verlangt, bleiben explizite Inhalte unscharf, bis du dein Alter bestätigst; Stripchat erhält laut eigener Angabe nur das Ergebnis.[[stripchat.av]]',
   'LiveJasmin-Mitglieder können ihre Daten über die Datenschutzeinstellungen und „Forget My Data“ löschen.[[livejasmin.forget]] Besucher aus Deutschland erfahren, dass das lokale Recht eine Altersprüfung verlangt.[[livejasmin.av]]']},
 ],
 'faq': [
  {'q': 'Ist Stripchat oder LiveJasmin kostenlos?', 'a': 'Stripchat beschreibt sich als in jedem Browser kostenlos nutzbar, Tokens sind optional.[[stripchat.free]] Die Basic-Mitgliedschaft von LiveJasmin enthält unbegrenzten Chat im Bereich Free Chat; für den privaten Chat braucht man Credits.[[livejasmin.basic]][[livejasmin.persecond]]'},
  {'q': 'Was ist günstiger, Stripchat oder LiveJasmin?', 'a': 'Keiner veröffentlicht eine einfache Preisliste. Stripchat zeigt Pakete in deinem Konto, die Preise hängen von Land und Zahlungsmethode ab.[[stripchat.cost]] LiveJasmin Premium beginnt mit dem Kauf von mindestens 27,99 Credits, der private Chat wird pro Sekunde abgerechnet.[[livejasmin.premium]][[livejasmin.persecond]] Vergleiche die Preise in deinem eigenen Konto.'},
  {'q': 'Wer hat die bessere Erstattungsregel?', 'a': 'Stripchat dokumentiert ein 48-Stunden-Fenster und Grenzen bei langen Private Shows, Spy Shows und Trinkgeldern.[[stripchat.refund]][[stripchat.tiprefund]] Eine LiveJasmin-Erstattungsrichtlinie haben wir in den geprüften Quellen nicht gefunden.'},
  {'q': 'Was steht auf meinem Kontoauszug?', 'a': 'Stripchat-Belastungen können Paymentico oder einen anderen Zahlungsanbieter zeigen.[[stripchat.descriptor]] LiveJasmin zeigt je nach Anbieter JWSbill.com oder CCbill.com.[[livejasmin.descriptor]]'},
 ]}
ru = {
 'keyword': 'stripchat или livejasmin', 'crumb': 'Stripchat или LiveJasmin',
 'title': 'Stripchat или LiveJasmin (2026): токены, кредиты, приватность',
 'description': 'Stripchat или LiveJasmin по официальной справке: бесплатный доступ, токены и кредиты, посекундная оплата, возвраты, название в выписке и приватность.',
 'h1': 'Stripchat или LiveJasmin: токены и кредиты, возвраты и приватность (2026)',
 'lead': 'Stripchat работает на токенах и бесплатен для просмотра; LiveJasmin работает на кредитах и берёт за приватный чат посекундно. Здесь собрано, что каждый документирует о цене, оплате, возвратах и приватности, чтобы понять, что подойдёт, до того как платить.',
 'card': 'Токены и кредиты, бесплатный доступ, возвраты, название в выписке и приватность: Stripchat и LiveJasmin.',
 'sections': [
  {'h2': 'Коротко', 'body': [
   '- **Stripchat** — если хотите смотреть бесплатно, использовать двухфакторную аутентификацию и иметь понятное окно возврата. Он описывает себя как бесплатный в любом браузере, токены необязательны,[[stripchat.free]] предлагает двухфакторную аутентификацию[[stripchat.twofa]] и принимает запросы на возврат в течение 48 часов.[[stripchat.refund]] Наша оценка — 7,8 из 10.',
   '- **LiveJasmin** — если вам нравится посекундная оплата в приватном чате. Базовое членство включает безлимитный чат в зоне Free Chat,[[livejasmin.basic]] а приватный чат оплачивается посекундно.[[livejasmin.persecond]] Наша оценка — 6,4 из 10.',
   'Полный [обзор Stripchat](/reviews/stripchat/), сравнение [Chaturbate или LiveJasmin](/compare/chaturbate-vs-livejasmin/) и рейтинг [лучшие вебкам-сайты](/best/cam-sites/).']},
  {'h2': 'Токены или кредиты', 'body': [
   'Токены Stripchat оплачивают чаевые и шоу Private, Exclusive Private, Spy и Group, а также альбомы моделей.[[stripchat.tokens]] Пакеты токенов и цены зависят от страны и способа оплаты и показываются после нажатия плюса; у больших пакетов выше скидка.[[stripchat.cost]]',
   'LiveJasmin работает на кредитах. Покупка минимум 27,99 кредита делает вас Premium-участником с приватным чатом, офлайн-сообщениями и Surprises.[[livejasmin.premium]] В приватном чате оплата посекундная.[[livejasmin.persecond]] SmartBuy может автоматически докупать кредиты, когда баланс падает до 7, с пакетом по умолчанию 27,99; в настройках его можно отключить.[[livejasmin.smartbuy]]']},
  {'h2': 'Членства и дополнения', 'body': [
   'Stripchat Ultimate добавляет режим невидимости, анонимные чаевые, безлимитные личные сообщения и превью трансляций. Он бывает месячным или годовым, в годовом 2 месяца в подарок, и не включает токены.[[stripchat.ultimate]] Каждый час 50 бесплатных токенов разыгрывают среди 10 пользователей с подтверждённой почтой, которые присоединились к раздаче; приз нужно забрать за 10 минут.[[stripchat.giveaway]] Stripchat также показывает VR-трансляции в браузере гарнитуры.[[stripchat.vr]]',
   'У LiveJasmin Pro Membership 30-дневный бесплатный пробный период, затем списание каждые 30 дней, пока его не отменить; отменить можно в любой момент.[[livejasmin.pro]] Купленные премиум-фото и видео остаются доступны 90 дней.[[livejasmin.content]]']},
  {'h2': 'Оплата, возвраты и выписка', 'body': [
   'Stripchat требует запрос на возврат в течение 48 часов после спорного события, а Private-шоу дольше 5 минут полностью не возвращаются.[[stripchat.refund]] Чаевые возвращают только при явной договорённости, Spy-шоу не покрываются.[[stripchat.tiprefund]] Списания с карты могут отображаться как Paymentico или другой платёжный провайдер.[[stripchat.descriptor]]',
   'Транзакции LiveJasmin отображаются как JWSbill.com или CCbill.com в зависимости от платёжного провайдера.[[livejasmin.descriptor]] Политику возврата LiveJasmin мы в проверенных источниках не нашли, поэтому перед крупным пакетом уточните у поддержки.']},
  {'h2': 'Приватность и проверка возраста', 'body': [
   'Stripchat предлагает двухфакторную аутентификацию для аккаунтов[[stripchat.twofa]] и позволяет деактивировать аккаунт в Settings and Privacy; полное удаление — отдельная процедура.[[stripchat.deactivate]] Там, где этого требует закон, откровенный контент остаётся размытым, пока вы не подтвердите возраст; Stripchat пишет, что получает только результат проверки.[[stripchat.av]]',
   'Участники LiveJasmin могут удалить свои данные в Privacy Settings через «Forget My Data».[[livejasmin.forget]] Посетителям из Германии сообщают, что местный закон требует проверки возраста.[[livejasmin.av]]']},
 ],
 'faq': [
  {'q': 'Stripchat или LiveJasmin — что бесплатно?', 'a': 'Stripchat описывает себя как бесплатный в любом браузере, токены необязательны.[[stripchat.free]] Базовое членство LiveJasmin включает безлимитный чат в зоне Free Chat; для приватного чата нужны кредиты.[[livejasmin.basic]][[livejasmin.persecond]]'},
  {'q': 'Что дешевле: Stripchat или LiveJasmin?', 'a': 'Ни один не публикует единый прайс. Stripchat показывает пакеты в аккаунте, цены зависят от страны и способа оплаты.[[stripchat.cost]] Premium у LiveJasmin начинается с покупки минимум 27,99 кредита, приватный чат оплачивается посекундно.[[livejasmin.premium]][[livejasmin.persecond]] Сравните цены в своём аккаунте.'},
  {'q': 'У кого лучше политика возврата?', 'a': 'Stripchat документирует окно в 48 часов и ограничения для долгих Private-шоу, Spy-шоу и чаевых.[[stripchat.refund]][[stripchat.tiprefund]] Политику возврата LiveJasmin мы в проверенных источниках не нашли.'},
  {'q': 'Что будет в выписке?', 'a': 'Списания Stripchat могут отображаться как Paymentico или другой платёжный провайдер.[[stripchat.descriptor]] LiveJasmin показывает JWSbill.com или CCbill.com в зависимости от провайдера.[[livejasmin.descriptor]]'},
 ]}
en['locales'] = {'de': de, 'ru': ru}
g = ROOT + 'compare__stripchat-vs-livejasmin.json'
json.dump(en, open(g, 'w', encoding='utf8'), indent=2, ensure_ascii=False); open(g, 'a').write('\n')
print('ok')
