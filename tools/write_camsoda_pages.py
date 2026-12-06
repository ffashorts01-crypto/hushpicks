# One-off generator (2026-12-06) for the two CamSoda token comparison pages (EN/DE/RU). Not idempotent-safe to hand edit afterwards.
import os, re, json
R = '/workspace/adult-reviews/site/src/pages'
def S(p, f): return f'<Src p="{p}" f="{f}" />'
def X(f): return f'<ExtSrc s="camsoda" f="{f}" />'
CB, SC = 'chaturbate', 'stripchat'
CBSUP = 'https://support.chaturbate.com/hc/en-us/articles/360038443751-What-is-a-supporter-membership'
CSTOK = 'https://camsoda.zendesk.com/hc/en-us/articles/47005742992915-How-much-is-a-token-and-what-are-the-token-packages-available'
CSAGE = 'https://camsodamodelsupport.zendesk.com/hc/en-us/articles/49691953860627-Why-do-I-need-to-age-verify-myself-to-access-CamSoda'
SCEX = 'https://support.stripchat.com/hc/en-us/articles/4410727786769-How-much-does-Stripchat-pay-payout-percentage-explained'

pages = {}

# ---------------- Chaturbate vs CamSoda ----------------
pages[('chaturbate-vs-camsoda', 'en')] = dict(
 pick=CB, crumb='Chaturbate vs CamSoda',
 title='Chaturbate vs CamSoda (2026): Token Prices & Fees',
 desc="Chaturbate vs CamSoda from official pages: CamSoda's five token packs ($9.99-$249.99), Chaturbate's $0.08 wire rate, Supporter and age checks.",
 h1='Chaturbate vs CamSoda: token prices, memberships and age checks (2026)',
 lead="Chaturbate and CamSoda both run on tokens. CamSoda publishes its complete list of five token packs; Chaturbate publishes a 200-token value and one wire rate. This page lines up the numbers each site itself publishes.",
 sources=[(CB,'supporter'),(CB,'pay'),(CB,'vat'),(CB,'refund'),(CB,'deactivate'),(CB,'av'),(CB,'tickets')],
 extra=[('Chaturbate','Official value of 200 tokens: $20.99 (Supporter membership article).',CBSUP,'2026-11-29'),
        ('CamSoda','Five token packages from 100 tokens for $9.99 to 3,100 tokens for $249.99; tokens are worth $0.05 to models.',CSTOK,'2026-12-06'),
        ('CamSoda','Age verification after sign-up where local law requires it; options vary by location.',CSAGE,'2026-12-06')],
 ids=(CB,'camsoda'),
 related=[('/reviews/chaturbate/','Chaturbate review'),('/compare/stripchat-vs-chaturbate/','Stripchat vs Chaturbate'),('/compare/chaturbate-vs-livejasmin/','Chaturbate vs LiveJasmin'),('/alternatives/chaturbate/','Chaturbate alternatives'),('/tools/token-calculator/','Token price calculator'),('/best/cam-sites/','Best cam sites')],
 faqs=[('Is CamSoda cheaper than Chaturbate?',f"At similar spend the published figures are close. CamSoda's 210-token pack costs $19.99, while Chaturbate states that 200 tokens are worth $20.99. At $250, CamSoda's 3,100-token pack costs $249.99 and a Chaturbate wire transfer is credited at $0.08 per token, which is 3,125 tokens.{S(CB,'pay')} Chaturbate does not publish its card packs, so the price shown at checkout decides."),
       ('How much is a CamSoda token?',f"CamSoda's published packs work out to between $0.100 per token (100 tokens for $9.99) and about $0.081 (3,100 tokens for $249.99). Tokens are worth $0.05 to models.{X('packages')}"),
       ('Can I pay for Chaturbate with crypto?',f"Yes. Chaturbate accepts cryptocurrency from 250 tokens, wire transfer from $250 and certified check or money order from $160, alongside Visa, Mastercard and Discover.{S(CB,'pay')}"),
       ('Do I have to verify my age?',f"It depends on where you are. Visitors from Germany are asked to verify their age before entering Chaturbate.{S(CB,'av')} CamSoda asks for verification where local law requires it.{X('ageverify')}")],
 body=lambda T: f"""
  <h2>Short answer</h2>
  <ul>
    <li><strong>Pick Chaturbate</strong> if you want a membership with a published price (Supporter, $19.95 a month) and the option to pay by crypto, wire, or check and money order as well as card.{S(CB,'supporter')}{S(CB,'pay')}</li>
    <li><strong>Pick CamSoda</strong> if you want to read a complete token price list before you register: five packs, from 100 tokens for $9.99 to 3,100 tokens for $249.99.{X('packages')}</li>
    <li>On refunds, billing names and leaving the site we could only find Chaturbate's rules in official sources; see below.</li>
  </ul>
  <h2>Token prices side by side</h2>
  <p>Both tables use only figures the sites publish themselves. Per-token prices are our own division of price by tokens.</p>
  {T}
  <p>At the small end, CamSoda's 210-token pack costs $19.99, while Chaturbate states that 200 tokens are worth $20.99. At the large end, a $250 wire transfer to Chaturbate is credited at $0.08 per token, which is 3,125 tokens,{S(CB,'pay')} against 3,100 tokens for $249.99 at CamSoda. Chaturbate's own card packs are not published, and depending on your region its price may include VAT.{S(CB,'vat')} CamSoda's table is in US dollars and we found no VAT statement, so the price at checkout is the one that counts.</p>
  <h2>Memberships and extras</h2>
  <p>Chaturbate Supporter costs $19.95 a month and adds an ad-free interface, private messages, anonymous tipping, room previews and a one-time bonus of 200 tokens.{S(CB,'supporter')} Some Chaturbate broadcasters also sell ticket shows, paid by tipping the requested number of tokens.{S(CB,'tickets')} We did not find a CamSoda membership price in the official pages we could open, so we make no claim about one.</p>
  <h2>Refunds, billing and leaving</h2>
  <p>Chaturbate sends billing questions and refunds to a billing support phone line, and refunds related to a broadcaster interaction go through a support ticket; tips are voluntary.{S(CB,'refund')} Accounts can be disabled from a link on the home page, and accounts disabled for more than 120 days cannot be reactivated.{S(CB,'deactivate')} We could not find CamSoda's refund rules, statement name or account-deletion steps in the official pages we could read, so we do not state them. Check them before you buy.</p>
  <h2>Age checks</h2>
  <p>Visitors from Germany are asked to verify their age (face scan or AgeKey) before entering Chaturbate.{S(CB,'av')} CamSoda asks you to verify after sign-up where local law requires it, with options that vary by location: a free credit-card check, a face scan, an ID check, Yoti Digital ID or a live video check with an agent.{X('ageverify')}</p>
  <h2>Which should you choose?</h2>
  <p>If transparent token pricing matters most, CamSoda is the one that shows its whole list. If you want a clear membership price and more ways to pay, Chaturbate documents more. Either way, buy the smallest pack first and read the refund rules before topping up. For a third option see <a href="/compare/stripchat-vs-chaturbate/">Stripchat vs Chaturbate</a>.</p>
""")

pages[('chaturbate-vs-camsoda', 'de')] = dict(
 pick=CB, crumb='Chaturbate vs CamSoda',
 title='Chaturbate vs CamSoda 2026: Token-Preise & Gebühren',
 desc='Chaturbate vs CamSoda aus offiziellen Seiten: fünf CamSoda-Tokenpakete (9,99-249,99 USD), Chaturbate-Überweisungskurs, Supporter, Altersprüfung.',
 h1='Chaturbate vs CamSoda: Token-Preise, Mitgliedschaft und Altersprüfung (2026)',
 lead='Chaturbate und CamSoda arbeiten beide mit Tokens. CamSoda veröffentlicht die vollständige Liste seiner fünf Tokenpakete; Chaturbate nennt einen Wert für 200 Tokens und einen Überweisungskurs. Diese Seite stellt die Zahlen gegenüber, die jede Plattform selbst veröffentlicht.',
 sources=[(CB,'supporter'),(CB,'pay'),(CB,'vat'),(CB,'refund'),(CB,'deactivate'),(CB,'av'),(CB,'tickets')],
 extra=[('Chaturbate','Offizieller Wert von 200 Tokens: 20,99 USD (Artikel zur Supporter-Mitgliedschaft).',CBSUP,'2026-11-29'),
        ('CamSoda','Fünf Tokenpakete von 100 Tokens für 9,99 USD bis 3.100 Tokens für 249,99 USD; Tokens sind für Models 0,05 USD wert.',CSTOK,'2026-12-06'),
        ('CamSoda','Altersprüfung nach der Anmeldung, wo das Recht sie verlangt; die Optionen hängen vom Standort ab.',CSAGE,'2026-12-06')],
 ids=(CB,'camsoda'),
 related=[('/de/reviews/chaturbate/','Chaturbate-Test'),('/de/compare/stripchat-vs-chaturbate/','Stripchat vs Chaturbate'),('/de/compare/chaturbate-vs-livejasmin/','Chaturbate vs LiveJasmin'),('/de/alternatives/chaturbate/','Chaturbate-Alternativen'),('/de/tools/token-rechner/','Token-Preisrechner'),('/de/best/cam-sites/','Beste Cam-Seiten')],
 faqs=[('Ist CamSoda günstiger als Chaturbate?',f"Bei ähnlichem Betrag liegen die veröffentlichten Zahlen nah beieinander. Das 210-Token-Paket von CamSoda kostet 19,99 USD, Chaturbate nennt für 200 Tokens einen Wert von 20,99 USD. Bei 250 USD kostet das 3.100-Token-Paket von CamSoda 249,99 USD, eine Überweisung an Chaturbate wird mit 0,08 USD pro Token gutgeschrieben, das sind 3.125 Tokens.{S(CB,'pay')} Chaturbate veröffentlicht seine Kartenpakete nicht, entscheidend ist also der Preis an der Kasse."),
       ('Was kostet ein CamSoda-Token?',f"Die veröffentlichten Pakete von CamSoda liegen zwischen 0,100 USD pro Token (100 Tokens für 9,99 USD) und etwa 0,081 USD (3.100 Tokens für 249,99 USD). Für Models ist ein Token 0,05 USD wert.{X('packages')}"),
       ('Kann ich bei Chaturbate mit Krypto zahlen?',f"Ja. Chaturbate akzeptiert Kryptowährung ab 250 Tokens, Überweisung ab 250 USD und beglaubigten Scheck oder Zahlungsanweisung ab 160 USD, außerdem Visa, Mastercard und Discover.{S(CB,'pay')}"),
       ('Muss ich mein Alter verifizieren?',f"Das hängt vom Standort ab. Besucher aus Deutschland werden vor dem Zutritt zu Chaturbate zur Altersprüfung aufgefordert.{S(CB,'av')} CamSoda verlangt die Prüfung dort, wo das Recht es vorschreibt.{X('ageverify')}")],
 body=lambda T: f"""
  <h2>Kurzantwort</h2>
  <ul>
    <li><strong>Chaturbate</strong> passt, wenn du eine Mitgliedschaft mit veröffentlichtem Preis willst (Supporter, 19,95 USD im Monat) und neben Karte auch per Krypto, Überweisung oder Scheck und Zahlungsanweisung zahlen möchtest.{S(CB,'supporter')}{S(CB,'pay')}</li>
    <li><strong>CamSoda</strong> passt, wenn du vor der Registrierung eine vollständige Token-Preisliste lesen willst: fünf Pakete, von 100 Tokens für 9,99 USD bis 3.100 Tokens für 249,99 USD.{X('packages')}</li>
    <li>Zu Erstattung, Buchungstext und Kontoschließung fanden wir in offiziellen Quellen nur die Regeln von Chaturbate; siehe unten.</li>
  </ul>
  <h2>Token-Preise im Vergleich</h2>
  <p>Beide Tabellen nutzen nur Zahlen, die die Plattformen selbst veröffentlichen. Die Preise pro Token sind unsere eigene Division von Preis durch Tokens.</p>
  {T}
  <p>Am unteren Ende kostet das 210-Token-Paket von CamSoda 19,99 USD, während Chaturbate für 200 Tokens einen Wert von 20,99 USD nennt. Am oberen Ende werden 250 USD per Überweisung bei Chaturbate mit 0,08 USD pro Token gutgeschrieben, also 3.125 Tokens,{S(CB,'pay')} gegenüber 3.100 Tokens für 249,99 USD bei CamSoda. Die Kartenpakete von Chaturbate sind nicht veröffentlicht, und je nach Region kann der Preis die Mehrwertsteuer enthalten.{S(CB,'vat')} Die Tabelle von CamSoda ist in US-Dollar, eine Aussage zur Mehrwertsteuer fanden wir nicht; maßgeblich ist der Preis an der Kasse.</p>
  <h2>Mitgliedschaft und Extras</h2>
  <p>Chaturbate Supporter kostet 19,95 USD im Monat und bringt eine werbefreie Oberfläche, private Nachrichten, anonymes Trinkgeld, Raumvorschauen und einen einmaligen Bonus von 200 Tokens.{S(CB,'supporter')} Manche Broadcaster verkaufen außerdem Ticket-Shows, bezahlt mit der verlangten Token-Zahl als Trinkgeld.{S(CB,'tickets')} Einen Mitgliedschaftspreis von CamSoda fanden wir auf den offiziellen Seiten, die wir öffnen konnten, nicht und behaupten dazu nichts.</p>
  <h2>Erstattung, Abrechnung und Kontoschließung</h2>
  <p>Chaturbate leitet Abrechnungsfragen und Erstattungen an eine Billing-Telefonhotline, Erstattungen im Zusammenhang mit einem Broadcaster laufen über ein Support-Ticket; Trinkgeld ist freiwillig.{S(CB,'refund')} Konten lassen sich über einen Link auf der Startseite deaktivieren; seit mehr als 120 Tagen deaktivierte Konten können nicht reaktiviert werden.{S(CB,'deactivate')} Erstattungsregeln, Buchungstext und Löschschritte von CamSoda fanden wir auf den lesbaren offiziellen Seiten nicht und nennen sie deshalb nicht. Prüfe sie vor dem Kauf.</p>
  <h2>Altersprüfung</h2>
  <p>Besucher aus Deutschland werden vor dem Zutritt zu Chaturbate zur Altersprüfung (Gesichtsscan oder AgeKey) aufgefordert.{S(CB,'av')} CamSoda verlangt die Prüfung nach der Anmeldung dort, wo das Recht es vorschreibt; die Optionen hängen vom Standort ab: kostenlose Kreditkartenprüfung, Gesichtsscan, Ausweisprüfung, Yoti Digital ID oder eine Live-Videoprüfung mit einem Mitarbeiter.{X('ageverify')}</p>
  <h2>Was passt zu dir?</h2>
  <p>Wenn transparente Token-Preise am wichtigsten sind, zeigt CamSoda seine ganze Liste. Wenn du einen klaren Mitgliedschaftspreis und mehr Zahlungswege willst, dokumentiert Chaturbate mehr. Kaufe in beiden Fällen zuerst das kleinste Paket und lies die Erstattungsregeln, bevor du aufstockst. Eine dritte Option findest du in <a href="/de/compare/stripchat-vs-chaturbate/">Stripchat vs Chaturbate</a>.</p>
""")

pages[('chaturbate-vs-camsoda', 'ru')] = dict(
 pick=CB, crumb='Chaturbate vs CamSoda',
 title='Chaturbate или CamSoda (2026): цены на токены',
 desc='Chaturbate и CamSoda по официальным данным: пять пакетов токенов CamSoda (9,99-249,99 USD), курс перевода Chaturbate, Supporter, проверка возраста.',
 h1='Chaturbate или CamSoda: цены на токены, подписка и проверка возраста (2026)',
 lead='Chaturbate и CamSoda работают на токенах. CamSoda публикует полный список из пяти пакетов; Chaturbate называет стоимость 200 токенов и один курс для банковского перевода. Здесь сопоставлены цифры, которые каждый сайт публикует сам.',
 sources=[(CB,'supporter'),(CB,'pay'),(CB,'vat'),(CB,'refund'),(CB,'deactivate'),(CB,'av'),(CB,'tickets')],
 extra=[('Chaturbate','Официальная оценка 200 токенов: 20,99 USD (статья о подписке Supporter).',CBSUP,'2026-11-29'),
        ('CamSoda','Пять пакетов токенов: от 100 токенов за 9,99 USD до 3100 токенов за 249,99 USD; для моделей токен стоит 0,05 USD.',CSTOK,'2026-12-06'),
        ('CamSoda','Проверка возраста после регистрации там, где её требует закон; варианты зависят от места.',CSAGE,'2026-12-06')],
 ids=(CB,'camsoda'),
 related=[('/ru/reviews/chaturbate/','Обзор Chaturbate'),('/ru/compare/stripchat-vs-chaturbate/','Stripchat или Chaturbate'),('/ru/compare/chaturbate-vs-livejasmin/','Chaturbate или LiveJasmin'),('/ru/alternatives/chaturbate/','Аналоги Chaturbate'),('/ru/tools/token-calculator/','Калькулятор цен на токены'),('/ru/best/cam-sites/','Лучшие вебкам-сайты')],
 faqs=[('CamSoda дешевле Chaturbate?',f"При похожей сумме опубликованные цифры близки. Пакет CamSoda на 210 токенов стоит 19,99 USD, а Chaturbate оценивает 200 токенов в 20,99 USD. На 250 USD пакет CamSoda на 3100 токенов стоит 249,99 USD, а банковский перевод на Chaturbate зачисляется по 0,08 USD за токен, то есть это 3125 токенов.{S(CB,'pay')} Карточные пакеты Chaturbate не опубликованы, поэтому решает цена на кассе."),
       ('Сколько стоит токен CamSoda?',f"Опубликованные пакеты CamSoda дают от 0,100 USD за токен (100 токенов за 9,99 USD) до примерно 0,081 USD (3100 токенов за 249,99 USD). Для моделей токен стоит 0,05 USD.{X('packages')}"),
       ('Можно ли платить на Chaturbate криптой?',f"Да. Chaturbate принимает криптовалюту от 250 токенов, банковский перевод от 250 USD и заверенный чек или денежный перевод от 160 USD, а также Visa, Mastercard и Discover.{S(CB,'pay')}"),
       ('Нужно ли подтверждать возраст?',f"Это зависит от места. Посетителей из Германии просят подтвердить возраст перед входом на Chaturbate.{S(CB,'av')} CamSoda требует проверку там, где этого требует закон.{X('ageverify')}")],
 body=lambda T: f"""
  <h2>Короткий ответ</h2>
  <ul>
    <li><strong>Chaturbate</strong> подойдёт, если нужна подписка с опубликованной ценой (Supporter, 19,95 USD в месяц) и оплата не только картой, но и криптой, банковским переводом, чеком или денежным переводом.{S(CB,'supporter')}{S(CB,'pay')}</li>
    <li><strong>CamSoda</strong> подойдёт, если хочется до регистрации увидеть полный прайс на токены: пять пакетов, от 100 токенов за 9,99 USD до 3100 токенов за 249,99 USD.{X('packages')}</li>
    <li>По возвратам, названию в выписке и закрытию аккаунта в официальных источниках мы нашли правила только Chaturbate; см. ниже.</li>
  </ul>
  <h2>Цены на токены рядом</h2>
  <p>В обеих таблицах только цифры, которые сайты публикуют сами. Цену за токен мы считаем сами: цена делится на число токенов.</p>
  {T}
  <p>В малом пакете CamSoda берёт 19,99 USD за 210 токенов, а Chaturbate оценивает 200 токенов в 20,99 USD. В крупном 250 USD банковским переводом на Chaturbate зачисляются по 0,08 USD за токен, то есть 3125 токенов,{S(CB,'pay')} а у CamSoda 3100 токенов стоят 249,99 USD. Карточные пакеты Chaturbate не опубликованы, и в зависимости от региона цена может включать НДС.{S(CB,'vat')} Таблица CamSoda дана в долларах США, заявления про НДС мы не нашли, поэтому важна цена на кассе.</p>
  <h2>Подписка и дополнения</h2>
  <p>Chaturbate Supporter стоит 19,95 USD в месяц и даёт интерфейс без рекламы, личные сообщения, анонимные чаевые, превью комнат и разовый бонус 200 токенов.{S(CB,'supporter')} Некоторые вещатели продают билеты на шоу, которые оплачиваются чаевыми в нужное число токенов.{S(CB,'tickets')} Цену подписки CamSoda на официальных страницах, которые удалось открыть, мы не нашли и ничего о ней не утверждаем.</p>
  <h2>Возвраты, выписка и закрытие аккаунта</h2>
  <p>Chaturbate направляет вопросы по оплате и возвраты на телефонную линию биллинга, а возвраты из-за взаимодействия с вещателем идут через тикет в поддержку; чаевые добровольны.{S(CB,'refund')} Аккаунт можно отключить по ссылке на главной странице, а отключённый больше 120 дней аккаунт восстановить нельзя.{S(CB,'deactivate')} Правила возврата CamSoda, название в выписке и шаги удаления аккаунта мы на читаемых официальных страницах не нашли, поэтому их не приводим. Проверьте их до покупки.</p>
  <h2>Проверка возраста</h2>
  <p>Посетителей из Германии перед входом на Chaturbate просят подтвердить возраст (скан лица или AgeKey).{S(CB,'av')} CamSoda просит пройти проверку после регистрации там, где этого требует закон; варианты зависят от места: бесплатная проверка банковской картой, скан лица, проверка документа, Yoti Digital ID или живая видеопроверка с оператором.{X('ageverify')}</p>
  <h2>Что выбрать</h2>
  <p>Если важнее всего прозрачные цены на токены, CamSoda показывает весь список. Если нужна понятная цена подписки и больше способов оплаты, Chaturbate документирует больше. В любом случае начните с самого маленького пакета и прочитайте правила возврата, прежде чем пополнять баланс. Третий вариант разобран в сравнении <a href="/ru/compare/stripchat-vs-chaturbate/">Stripchat или Chaturbate</a>.</p>
""")

# ---------------- Stripchat vs CamSoda ----------------
pages[('stripchat-vs-camsoda', 'en')] = dict(
 pick=SC, crumb='Stripchat vs CamSoda',
 title='Stripchat vs CamSoda (2026): Token Packs & Refunds',
 desc="Stripchat vs CamSoda from official pages: Stripchat's example packs vs CamSoda's five token packs, free access, refunds, age checks.",
 h1='Stripchat vs CamSoda: token packs, refunds and age checks compared (2026)',
 lead="Stripchat and CamSoda both sell tokens in packs. CamSoda publishes a fixed list of five; Stripchat publishes an example table and says live prices depend on your country and payment method. Here are both side by side, using only each site's own pages.",
 sources=[(SC,'free'),(SC,'cost'),(SC,'packages'),(SC,'ultimate'),(SC,'giveaway'),(SC,'refund'),(SC,'descriptor'),(SC,'twofa'),(SC,'av')],
 extra=[('Stripchat','Official example table of token packs (200 tokens for $20.99 up to 12,570 for $999.99); live packs depend on country and payment method.',SCEX,'2026-11-29'),
        ('CamSoda','Five token packages from 100 tokens for $9.99 to 3,100 tokens for $249.99; tokens are worth $0.05 to models.',CSTOK,'2026-12-06'),
        ('CamSoda','Age verification after sign-up where local law requires it; options vary by location.',CSAGE,'2026-12-06')],
 ids=(SC,'camsoda'),
 related=[('/reviews/stripchat/','Stripchat review'),('/guides/stripchat-christmas-deals/','Stripchat Christmas deals 2026'),('/compare/stripchat-vs-chaturbate/','Stripchat vs Chaturbate'),('/compare/stripchat-vs-livejasmin/','Stripchat vs LiveJasmin'),('/tools/token-calculator/','Token price calculator'),('/best/cam-sites/','Best cam sites')],
 faqs=[('Is Stripchat or CamSoda cheaper?',f"On the published figures CamSoda lists slightly more tokens for similar money: 210 tokens for $19.99 against Stripchat's example of 200 for $20.99, and 1,205 for $99.99 against 1,100 for $96.99. Stripchat's table is an example, and real prices depend on country, payment method and personal offers.{S(SC,'cost')}{S(SC,'packages')} Check the price at checkout."),
       ('Is Stripchat free to use?',f"Stripchat describes itself as free to use in any browser, with tokens optional.{S(SC,'free')} We did not find a comparable statement in the CamSoda pages we could read."),
       ('How long do I have to ask for a refund?',f"Stripchat requires refund requests within 48 hours of the disputed event, and Private shows over 5 minutes are not fully refundable.{S(SC,'refund')} We could not find CamSoda's refund rules in its official pages."),
       ('Is there a Stripchat deal for Christmas?',"Stripchat has announced holiday offers from 23 December 2026. See our <a href=\"/guides/stripchat-christmas-deals/\">Stripchat Christmas deals</a> page for what was announced.")],
 body=lambda T: f"""
  <h2>Short answer</h2>
  <ul>
    <li><strong>Pick Stripchat</strong> if you want to browse free in any browser, use two-factor authentication and have a documented 48-hour refund window.{S(SC,'free')}{S(SC,'twofa')}{S(SC,'refund')}</li>
    <li><strong>Pick CamSoda</strong> if you prefer a short, fixed price list you can read before signing up: five packs from 100 tokens for $9.99 to 3,100 tokens for $249.99.{X('packages')}</li>
    <li>Stripchat has announced holiday offers from 23 December; see the <a href="/guides/stripchat-christmas-deals/">Christmas deals page</a>.</li>
  </ul>
  <h2>Token packs side by side</h2>
  <p>Both tables use only figures the sites publish themselves. Per-token prices are our own division of price by tokens.</p>
  {T}
  <p>At comparable sizes CamSoda lists slightly more tokens for similar money: 210 tokens for $19.99 against Stripchat's example of 200 for $20.99, 550 for $49.99 against 540 for $49.99, and 1,205 for $99.99 against 1,100 for $96.99. Stripchat's list goes much higher, up to 12,570 tokens for $999.99, while CamSoda's largest pack is 3,100. Stripchat says packages and prices depend on your country and payment method and are shown after you click the plus button, with bigger packages carrying bigger discounts,{S(SC,'cost')} so treat its table as an example, not a quote.</p>
  <h2>Memberships and free tokens</h2>
  <p>Stripchat Ultimate adds invisible mode, anonymous tips, unlimited private messages and stream previews; it can be monthly or annual and does not include tokens.{S(SC,'ultimate')} Every hour 50 free tokens go to 10 users with a verified email who join the giveaway.{S(SC,'giveaway')} We did not find a CamSoda membership price or giveaway in the official pages we could open, so we make no claim about either.</p>
  <h2>Refunds, billing and security</h2>
  <p>Stripchat refund requests must arrive within 48 hours of the disputed event.{S(SC,'refund')} Card charges may appear under Paymentico or another payment provider rather than Stripchat,{S(SC,'descriptor')} and two-factor authentication is available.{S(SC,'twofa')} We could not find CamSoda's refund rules, statement name or security options in the official pages we could read, so we do not state them. Check them before you buy.</p>
  <h2>Age checks</h2>
  <p>Where local law requires it, Stripchat keeps explicit content blurred until you verify your age through a partner, and says it receives only the pass result.{S(SC,'av')} CamSoda asks you to verify after sign-up where local law requires it, with options that vary by location: a free credit-card check, a face scan, an ID check, Yoti Digital ID or a live video check with an agent.{X('ageverify')}</p>
  <h2>Which should you choose?</h2>
  <p>If you want documented refund, billing and security rules, Stripchat publishes more. If you want a short price list with no guesswork about pack sizes, CamSoda is simpler to read. Start with a small pack either way. For another angle see <a href="/compare/stripchat-vs-chaturbate/">Stripchat vs Chaturbate</a>.</p>
""")

pages[('stripchat-vs-camsoda', 'de')] = dict(
 pick=SC, crumb='Stripchat vs CamSoda',
 title='Stripchat vs CamSoda 2026: Tokenpakete & Erstattung',
 desc='Stripchat vs CamSoda aus offiziellen Seiten: Stripchat-Beispielpakete vs fünf CamSoda-Tokenpakete, Gratis-Zugang, Erstattung, Altersprüfung.',
 h1='Stripchat vs CamSoda: Tokenpakete, Erstattung und Altersprüfung im Vergleich (2026)',
 lead='Stripchat und CamSoda verkaufen beide Tokens in Paketen. CamSoda veröffentlicht eine feste Liste mit fünf Paketen; Stripchat veröffentlicht eine Beispieltabelle und sagt, dass die echten Preise von Land und Zahlungsart abhängen. Hier beide nebeneinander, nur mit den Angaben der Plattformen selbst.',
 sources=[(SC,'free'),(SC,'cost'),(SC,'packages'),(SC,'ultimate'),(SC,'giveaway'),(SC,'refund'),(SC,'descriptor'),(SC,'twofa'),(SC,'av')],
 extra=[('Stripchat','Offizielle Beispieltabelle der Tokenpakete (200 Tokens für 20,99 USD bis 12.570 für 999,99 USD); die echten Pakete hängen von Land und Zahlungsart ab.',SCEX,'2026-11-29'),
        ('CamSoda','Fünf Tokenpakete von 100 Tokens für 9,99 USD bis 3.100 Tokens für 249,99 USD; Tokens sind für Models 0,05 USD wert.',CSTOK,'2026-12-06'),
        ('CamSoda','Altersprüfung nach der Anmeldung, wo das Recht sie verlangt; die Optionen hängen vom Standort ab.',CSAGE,'2026-12-06')],
 ids=(SC,'camsoda'),
 related=[('/de/reviews/stripchat/','Stripchat-Test'),('/de/guides/stripchat-christmas-deals/','Stripchat Weihnachtsangebote 2026'),('/de/compare/stripchat-vs-chaturbate/','Stripchat vs Chaturbate'),('/de/compare/stripchat-vs-livejasmin/','Stripchat vs LiveJasmin'),('/de/tools/token-rechner/','Token-Preisrechner'),('/de/best/cam-sites/','Beste Cam-Seiten')],
 faqs=[('Ist Stripchat oder CamSoda günstiger?',f"Nach den veröffentlichten Zahlen listet CamSoda bei ähnlichem Betrag etwas mehr Tokens: 210 Tokens für 19,99 USD gegenüber dem Stripchat-Beispiel von 200 für 20,99 USD und 1.205 für 99,99 USD gegenüber 1.100 für 96,99 USD. Die Stripchat-Tabelle ist ein Beispiel, die echten Preise hängen von Land, Zahlungsart und persönlichen Angeboten ab.{S(SC,'cost')}{S(SC,'packages')} Prüfe den Preis an der Kasse."),
       ('Ist Stripchat kostenlos nutzbar?',f"Stripchat beschreibt sich als kostenlos in jedem Browser nutzbar, Tokens sind optional.{S(SC,'free')} Eine vergleichbare Aussage fanden wir auf den lesbaren CamSoda-Seiten nicht."),
       ('Wie lange kann ich eine Erstattung beantragen?',f"Stripchat verlangt Erstattungsanträge innerhalb von 48 Stunden nach dem strittigen Ereignis; Private Shows über 5 Minuten sind nicht vollständig erstattbar.{S(SC,'refund')} Die Erstattungsregeln von CamSoda fanden wir auf den offiziellen Seiten nicht."),
       ('Gibt es ein Stripchat-Angebot zu Weihnachten?','Stripchat hat Feiertagsangebote ab dem 23. Dezember 2026 angekündigt. Was genau angekündigt wurde, steht auf unserer Seite <a href="/de/guides/stripchat-christmas-deals/">Stripchat Weihnachtsangebote</a>.')],
 body=lambda T: f"""
  <h2>Kurzantwort</h2>
  <ul>
    <li><strong>Stripchat</strong> passt, wenn du kostenlos in jedem Browser stöbern, Zwei-Faktor-Authentifizierung nutzen und ein dokumentiertes 48-Stunden-Erstattungsfenster haben willst.{S(SC,'free')}{S(SC,'twofa')}{S(SC,'refund')}</li>
    <li><strong>CamSoda</strong> passt, wenn du eine kurze, feste Preisliste vor der Anmeldung lesen willst: fünf Pakete von 100 Tokens für 9,99 USD bis 3.100 Tokens für 249,99 USD.{X('packages')}</li>
    <li>Stripchat hat Feiertagsangebote ab dem 23. Dezember angekündigt; siehe die Seite <a href="/de/guides/stripchat-christmas-deals/">Weihnachtsangebote</a>.</li>
  </ul>
  <h2>Tokenpakete im Vergleich</h2>
  <p>Beide Tabellen nutzen nur Zahlen, die die Plattformen selbst veröffentlichen. Die Preise pro Token sind unsere eigene Division von Preis durch Tokens.</p>
  {T}
  <p>Bei vergleichbaren Größen listet CamSoda etwas mehr Tokens für ähnlich viel Geld: 210 Tokens für 19,99 USD gegenüber dem Stripchat-Beispiel von 200 für 20,99 USD, 550 für 49,99 USD gegenüber 540 für 49,99 USD und 1.205 für 99,99 USD gegenüber 1.100 für 96,99 USD. Die Liste von Stripchat reicht deutlich höher, bis 12.570 Tokens für 999,99 USD, das größte CamSoda-Paket hat 3.100. Stripchat sagt, Pakete und Preise hängen von Land und Zahlungsart ab und erscheinen nach einem Klick auf das Plus, größere Pakete haben größere Rabatte;{S(SC,'cost')} die Tabelle ist also ein Beispiel, kein Angebot.</p>
  <h2>Mitgliedschaft und Gratis-Tokens</h2>
  <p>Stripchat Ultimate bringt unsichtbaren Modus, anonymes Trinkgeld, unbegrenzte private Nachrichten und Stream-Vorschauen; es gibt monatlich oder jährlich und enthält keine Tokens.{S(SC,'ultimate')} Jede Stunde gehen 50 Gratis-Tokens an 10 Nutzer mit bestätigter E-Mail, die an der Verlosung teilnehmen.{S(SC,'giveaway')} Einen Mitgliedschaftspreis oder eine Verlosung von CamSoda fanden wir auf den offiziellen Seiten, die wir öffnen konnten, nicht und behaupten dazu nichts.</p>
  <h2>Erstattung, Abrechnung und Sicherheit</h2>
  <p>Erstattungsanträge bei Stripchat müssen innerhalb von 48 Stunden nach dem strittigen Ereignis eingehen.{S(SC,'refund')} Kartenbuchungen können unter Paymentico oder einem anderen Zahlungsanbieter statt Stripchat erscheinen,{S(SC,'descriptor')} und Zwei-Faktor-Authentifizierung ist verfügbar.{S(SC,'twofa')} Erstattungsregeln, Buchungstext und Sicherheitsoptionen von CamSoda fanden wir auf den lesbaren offiziellen Seiten nicht und nennen sie deshalb nicht. Prüfe sie vor dem Kauf.</p>
  <h2>Altersprüfung</h2>
  <p>Wo das Recht es verlangt, bleiben bei Stripchat explizite Inhalte unscharf, bis du dein Alter über einen Partner bestätigst; Stripchat sagt, es erhalte nur das Ergebnis.{S(SC,'av')} CamSoda verlangt die Prüfung nach der Anmeldung dort, wo das Recht es vorschreibt; die Optionen hängen vom Standort ab: kostenlose Kreditkartenprüfung, Gesichtsscan, Ausweisprüfung, Yoti Digital ID oder eine Live-Videoprüfung mit einem Mitarbeiter.{X('ageverify')}</p>
  <h2>Was passt zu dir?</h2>
  <p>Wenn du dokumentierte Regeln zu Erstattung, Abrechnung und Sicherheit willst, veröffentlicht Stripchat mehr. Wenn du eine kurze Preisliste ohne Rätsel um Paketgrößen willst, ist CamSoda einfacher zu lesen. Beginne in beiden Fällen mit einem kleinen Paket. Einen weiteren Blickwinkel bietet <a href="/de/compare/stripchat-vs-chaturbate/">Stripchat vs Chaturbate</a>.</p>
""")

pages[('stripchat-vs-camsoda', 'ru')] = dict(
 pick=SC, crumb='Stripchat vs CamSoda',
 title='Stripchat или CamSoda (2026): пакеты токенов',
 desc='Stripchat и CamSoda по официальным данным: примерные пакеты Stripchat и пять пакетов CamSoda, бесплатный доступ, возвраты, проверка возраста.',
 h1='Stripchat или CamSoda: пакеты токенов, возвраты и проверка возраста (2026)',
 lead='Stripchat и CamSoda продают токены пакетами. CamSoda публикует фиксированный список из пяти; Stripchat даёт примерную таблицу и пишет, что реальные цены зависят от страны и способа оплаты. Ниже оба сайта рядом, только по их собственным страницам.',
 sources=[(SC,'free'),(SC,'cost'),(SC,'packages'),(SC,'ultimate'),(SC,'giveaway'),(SC,'refund'),(SC,'descriptor'),(SC,'twofa'),(SC,'av')],
 extra=[('Stripchat','Официальная примерная таблица пакетов токенов (от 200 токенов за 20,99 USD до 12 570 за 999,99 USD); реальные пакеты зависят от страны и способа оплаты.',SCEX,'2026-11-29'),
        ('CamSoda','Пять пакетов токенов: от 100 токенов за 9,99 USD до 3100 токенов за 249,99 USD; для моделей токен стоит 0,05 USD.',CSTOK,'2026-12-06'),
        ('CamSoda','Проверка возраста после регистрации там, где её требует закон; варианты зависят от места.',CSAGE,'2026-12-06')],
 ids=(SC,'camsoda'),
 related=[('/ru/reviews/stripchat/','Обзор Stripchat'),('/ru/guides/stripchat-christmas-deals/','Акции Stripchat на Рождество 2026'),('/ru/compare/stripchat-vs-chaturbate/','Stripchat или Chaturbate'),('/ru/compare/stripchat-vs-livejasmin/','Stripchat или LiveJasmin'),('/ru/tools/token-calculator/','Калькулятор цен на токены'),('/ru/best/cam-sites/','Лучшие вебкам-сайты')],
 faqs=[('Что дешевле, Stripchat или CamSoda?',f"По опубликованным цифрам CamSoda при похожей сумме даёт чуть больше токенов: 210 за 19,99 USD против примера Stripchat в 200 за 20,99 USD и 1205 за 99,99 USD против 1100 за 96,99 USD. Таблица Stripchat — пример, а реальные цены зависят от страны, способа оплаты и персональных предложений.{S(SC,'cost')}{S(SC,'packages')} Проверяйте цену на кассе."),
       ('Stripchat бесплатный?',f"Stripchat описывает себя как бесплатный в любом браузере, токены необязательны.{S(SC,'free')} Подобного заявления на читаемых страницах CamSoda мы не нашли."),
       ('Сколько времени есть на запрос возврата?',f"Stripchat принимает запросы на возврат в течение 48 часов после спорного события; Private-шоу дольше 5 минут возвращаются не полностью.{S(SC,'refund')} Правила возврата CamSoda на официальных страницах мы не нашли."),
       ('Есть ли у Stripchat акция на Рождество?','Stripchat объявил праздничные предложения с 23 декабря 2026 года. Что именно объявлено, написано на странице <a href="/ru/guides/stripchat-christmas-deals/">Акции Stripchat на Рождество</a>.')],
 body=lambda T: f"""
  <h2>Короткий ответ</h2>
  <ul>
    <li><strong>Stripchat</strong> подойдёт, если хочется смотреть бесплатно в любом браузере, включить двухфакторную защиту и иметь задокументированное окно возврата 48 часов.{S(SC,'free')}{S(SC,'twofa')}{S(SC,'refund')}</li>
    <li><strong>CamSoda</strong> подойдёт, если нужен короткий фиксированный прайс до регистрации: пять пакетов от 100 токенов за 9,99 USD до 3100 токенов за 249,99 USD.{X('packages')}</li>
    <li>Stripchat объявил праздничные предложения с 23 декабря; см. страницу <a href="/ru/guides/stripchat-christmas-deals/">акций на Рождество</a>.</li>
  </ul>
  <h2>Пакеты токенов рядом</h2>
  <p>В обеих таблицах только цифры, которые сайты публикуют сами. Цену за токен мы считаем сами: цена делится на число токенов.</p>
  {T}
  <p>В сопоставимых размерах CamSoda даёт чуть больше токенов за похожие деньги: 210 за 19,99 USD против примера Stripchat в 200 за 20,99 USD, 550 за 49,99 USD против 540 за 49,99 USD и 1205 за 99,99 USD против 1100 за 96,99 USD. Список Stripchat идёт гораздо выше, до 12 570 токенов за 999,99 USD, а самый большой пакет CamSoda — 3100. Stripchat пишет, что пакеты и цены зависят от страны и способа оплаты и появляются после нажатия на плюс, а большие пакеты дешевле в пересчёте на токен;{S(SC,'cost')} таблицу стоит считать примером, а не предложением.</p>
  <h2>Подписка и бесплатные токены</h2>
  <p>Stripchat Ultimate добавляет невидимый режим, анонимные чаевые, неограниченные личные сообщения и превью трансляций; она бывает месячной или годовой и токены не включает.{S(SC,'ultimate')} Каждый час 50 бесплатных токенов получают 10 пользователей с подтверждённой почтой, участвующих в розыгрыше.{S(SC,'giveaway')} Цену подписки или розыгрыш у CamSoda на официальных страницах, которые удалось открыть, мы не нашли и ничего об этом не утверждаем.</p>
  <h2>Возвраты, выписка и безопасность</h2>
  <p>Запрос на возврат в Stripchat должен прийти в течение 48 часов после спорного события.{S(SC,'refund')} Списания по карте могут отображаться как Paymentico или другой платёжный провайдер, а не Stripchat,{S(SC,'descriptor')} и доступна двухфакторная аутентификация.{S(SC,'twofa')} Правила возврата CamSoda, название в выписке и настройки безопасности мы на читаемых официальных страницах не нашли, поэтому их не приводим. Проверьте их до покупки.</p>
  <h2>Проверка возраста</h2>
  <p>Там, где этого требует закон, Stripchat держит откровенный контент размытым, пока вы не подтвердите возраст через партнёра; сайт пишет, что получает только результат проверки.{S(SC,'av')} CamSoda просит пройти проверку после регистрации там, где этого требует закон; варианты зависят от места: бесплатная проверка банковской картой, скан лица, проверка документа, Yoti Digital ID или живая видеопроверка с оператором.{X('ageverify')}</p>
  <h2>Что выбрать</h2>
  <p>Если нужны задокументированные правила возврата, оплаты и безопасности, больше публикует Stripchat. Если нужен короткий прайс без догадок о размерах пакетов, CamSoda проще читать. В любом случае начните с небольшого пакета. Ещё один ракурс — <a href="/ru/compare/stripchat-vs-chaturbate/">Stripchat или Chaturbate</a>.</p>
""")

LBL={'en':'source','de':'Quelle','ru':'источник'}
def _url(tag):
    m=re.match(r'<Src p="(\w+)" f="(\w+)" />',tag)
    if m: return json.load(open(f'/workspace/adult-reviews/site/src/data/facts/{m.group(1)}.json'))['facts'][m.group(2)]['source'] if isinstance(json.load(open(f'/workspace/adult-reviews/site/src/data/facts/{m.group(1)}.json'))['facts'],dict) else [x for x in json.load(open(f'/workspace/adult-reviews/site/src/data/facts/{m.group(1)}.json'))['facts'] if x['id']==m.group(2)][0]['source']
    m=re.match(r'<ExtSrc s="camsoda" f="(\w+)" />',tag)
    return json.load(open('/workspace/adult-reviews/site/src/data/extra_facts.json'))['camsoda']['facts'][0 if m.group(1)=='packages' else 1]['source']
def faqhtml(a,lang):
    return re.sub(r'<(?:Ext)?Src [^>]*/>',lambda m:f' <a class="src" href="{_url(m.group(0))}" rel="nofollow noopener" target="_blank">{LBL[lang]}</a>',a)
def esc(s): return s.replace('"', '&quot;')
for (slug, lang), d in pages.items():
    depth = {'en': '../../', 'de': '../../../', 'ru': '../../../'}[lang]
    folder = {'en': 'compare', 'de': 'de/compare', 'ru': 'ru/compare'}[lang]
    srcs = ', '.join(f"['{p}', '{f}']" for p, f in d['sources'])
    rel = ', '.join("{ href: '%s', label: '%s' }" % (h, l) for h, l in d['related'])
    extra = ', '.join("{ name: '%s', text: '%s', url: '%s', checked: '%s' }" % (n, t.replace("'", "\\'"), u, c) for n, t, u, c in d['extra'])
    faqs = ',\n    '.join("{ q: '%s', a: '%s' }" % (q.replace("'", "\\'"), faqhtml(a,lang).replace("'", "\\'")) for q, a in d['faqs'])
    table = f'<TokenTable ids={{["{d["ids"][0]}", "{d["ids"][1]}"]}} />'
    assert len(d['title']) <= 60 and len(d['desc']) <= 155, (slug, lang, len(d['title']), len(d['desc']))
    out = f"""---
import GuidePage from '{depth}components/GuidePage.astro';
import Src from '{depth}components/Src.astro';
import ExtSrc from '{depth}components/ExtSrc.astro';
import TokenTable from '{depth}components/TokenTable.astro';
---
<GuidePage cat="cam" crumbName="{esc(d['crumb'])}" published="2026-12-06" pick="{d['pick']}"
  title="{esc(d['title'])}"
  description="{esc(d['desc'])}"
  h1="{esc(d['h1'])}"
  lead="{esc(d['lead'])}"
  sources={{[{srcs}]}}
  extraSources={{[{extra}]}}
  related={{[{rel}]}}
  faqs={{[
    {faqs},
  ]}}>
{d['body'](table)}
</GuidePage>
"""
    p = f'{R}/{folder}/{slug}.astro'
    open(p, 'w', encoding='utf8').write(out)
    print('wrote', p)
