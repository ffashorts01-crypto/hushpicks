import json, csv, os
D="2026-11-28"
OUT=os.environ.get("HP_SITE",os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
U={ # source URLs
 "candy_subs":"https://candy.ai/subscriptions",
 "candy_paid":"https://everai.zendesk.com/hc/en-us/articles/44102896051481-What-can-I-do-as-a-paid-user",
 "candy_plus":"https://everai.zendesk.com/hc/en-us/articles/55659274151961-What-is-Premium-Plus",
 "candy_free":"https://everai.zendesk.com/hc/en-us/articles/44221410602649-What-can-I-do-as-a-free-user",
 "candy_tokens":"https://everai.zendesk.com/hc/en-us/articles/44107152413721-What-can-I-do-with-tokens",
 "candy_refund":"https://everai.zendesk.com/hc/en-us/articles/31412767929881-Am-I-eligible-for-a-refund",
 "candy_billing":"https://everai.zendesk.com/hc/en-us/articles/37774302428057-What-s-the-charge-in-the-billing-statement",
 "candy_pay":"https://everai.zendesk.com/hc/en-us/articles/37064851811737-What-are-the-accepted-payment-methods",
 "candy_delete":"https://everai.zendesk.com/hc/en-us/articles/44221693958169-How-can-I-delete-my-account-with-you",
 "candy_cancel":"https://everai.zendesk.com/hc/en-us/articles/63174958446617-Does-Canceling-My-Subscription-Automatically-Give-Me-a-Refund",
 "candy_home":"https://candy.ai/",
 "replika_choose":"https://help.replika.com/hc/en-us/articles/39551043419149-Choosing-a-Subscription",
 "replika_ultra":"https://help.replika.com/hc/en-us/articles/37292892831885-What-is-Replika-Ultra",
 "replika_as":"https://apps.apple.com/us/app/replika-ai-companion-chat/id1158555867",
 "replika_delete":"https://help.replika.com/hc/en-us/articles/115001095932-How-do-I-delete-my-account",
 "replika_privacy":"https://replika.com/legal/privacy/en",
 "nomi_as":"https://apps.apple.com/us/app/nomi-ai-companion-with-a-soul/id6450270929",
 "nomi_wiki":"https://wiki.nomi.ai/Does_Nomi_offer_refunds%3F",
 "nomi_refund":"https://nomi.ai/refund-policy/",
 "nomi_cancel":"https://nomi.ai/cancellation-policy/",
 "kin_as":"https://apps.apple.com/us/app/kindroid-your-personal-ai/id6451038161",
 "kin_subs":"https://kindroid.ai/v2/docs/subscriptions/",
 "kin_iap":"https://kindroid.ai/v2/docs/in-app-purchases/",
 "of_price":"https://onlyfans.com/help/196/217/218",
 "of_pay":"https://onlyfans.com/help/258/272/275",
 "of_statement":"https://onlyfans.com/help/258/272/276",
 "of_cancel":"https://onlyfans.com/help/258/263/267",
 "of_trials":"https://onlyfans.com/help/258/263/268",
 "of_age":"https://onlyfans.com/help/258/259/261",
 "of_delete":"https://onlyfans.com/help/258/259/262",
 "fs_follow":"https://help.fansly.com/en/articles/12313819-difference-between-following-and-subscribing",
 "fs_tiers":"https://help.fansly.com/en/articles/12314338-changing-subscription-tiers",
 "fs_renew":"https://help.fansly.com/en/articles/12314286-what-is-auto-renew",
 "fs_currency":"https://help.fansly.com/en/articles/10544591-what-currency-does-fansly-use",
 "fs_inactive":"https://help.fansly.com/en/articles/12328836-what-is-an-inactive-status-charge",
 "fs_av":"https://help.fansly.com/en/articles/11845000-global-age-verification-requirement",
 "fs_av_us":"https://help.fansly.com/en/articles/12871972-u-s-age-verification-requirement",
 "fs_find":"https://help.fansly.com/en/articles/12845175-how-can-i-find-new-content",
 "fs_download":"https://help.fansly.com/en/articles/10544527-downloading-media-on-fansly",
 "fs_home":"https://fansly.com/",
 "fv_subs":"https://help.fanvue.com/en/articles/7860795-how-do-fanvue-subscriptions-work",
 "fv_pay":"https://help.fanvue.com/en/articles/7860539-payment-methods-on-fanvue",
 "fv_statement":"https://help.fanvue.com/en/articles/10476796-how-does-fanvue-show-up-on-my-bank-statement",
 "fv_home":"https://www.fanvue.com/",
 "lf_signup":"https://loyalfans.zendesk.com/hc/en-us/articles/9454876274204-How-to-sign-up-for-LoyalFans-com",
 "lf_sub":"https://loyalfans.zendesk.com/hc/en-us/articles/9455788025244-What-do-you-get-with-a-subscription",
 "lf_trials":"https://loyalfans.zendesk.com/hc/en-us/articles/9455895732380-Free-Trials-Discounted-Subscriptions-and-Bundles",
 "lf_cancel":"https://loyalfans.zendesk.com/hc/en-us/articles/9455677313820-How-to-cancel-a-subscription",
 "lf_store":"https://loyalfans.zendesk.com/hc/en-us/articles/9455997880348-Video-Store-Streaming-Downloads-and-Discounts",
 "lf_home":"https://www.loyalfans.com/",
 "sc_free":"https://support.stripchat.com/hc/en-us/articles/4410728046481-What-is-Stripchat-and-is-it-free-to-use",
 "sc_tokens":"https://support.stripchat.com/hc/en-us/articles/4410728004113-What-are-Stripchat-tokens-and-why-do-I-need-them",
 "sc_cost":"https://support.stripchat.com/hc/en-us/articles/4410727942545-How-much-does-a-token-cost",
 "sc_ult":"https://support.stripchat.com/hc/en-us/articles/4410734551057-What-is-Ultimate-subscription-and-how-can-I-become-an-Ultimate-member",
 "sc_refund":"https://support.stripchat.com/hc/en-us/articles/12809525558417-Tokens-Refund-Policy",
 "sc_paymentico":"https://support.stripchat.com/hc/en-us/articles/51423609884433-Why-does-Paymentico-appear-on-my-bank-statement",
 "sc_cards":"https://support.stripchat.com/hc/en-us/articles/4410734519825-Can-I-buy-tokens-with-a-debit-prepaid-virtual-card",
 "sc_delete":"https://support.stripchat.com/hc/en-us/articles/46051103546129-How-to-delete-my-account",
 "sc_2fa":"https://support.stripchat.com/hc/en-us/articles/4410727918481-Two-factor-authentication-how-to-set-it-up",
 "sc_home":"https://stripchat.com/",
 "cb_supp":"https://support.chaturbate.com/hc/en-us/articles/360038443751-What-is-a-supporter-membership",
 "cb_buy":"https://support.chaturbate.com/hc/en-us/articles/360036511091-How-do-I-buy-tokens",
 "cb_vat":"https://support.chaturbate.com/hc/en-us/articles/54134890355988-Do-token-prices-include-VAT-Why-is-my-token-price-higher",
 "cb_refund":"https://support.chaturbate.com/hc/en-us/articles/360034119311-How-do-I-get-a-refund",
 "cb_deact":"https://support.chaturbate.com/hc/en-us/articles/360036103452-How-do-I-deactivate-my-account",
 "cb_supp_cancel":"https://support.chaturbate.com/hc/en-us/articles/360036468611-How-do-I-cancel-my-supporter-membership",
 "cb_home":"https://chaturbate.com/",
 "lj_faq":"https://www.livejasmin.com/en/faq",
 "lj_home":"https://www.livejasmin.com/",
 "am_free":"https://help.ashleymadison.com/en/articles/271991-discounts-free-trials",
 "am_billing":"https://help.ashleymadison.com/en/articles/262516-billing-payments",
 "am_refunds":"https://help.ashleymadison.com/en/articles/271996-refunds",
 "am_account":"https://help.ashleymadison.com/en/articles/271998-your-account",
 "am_as":"https://apps.apple.com/us/app/ashley-madison-discreet-dating/id359478823",
 "am_home":"https://www.ashleymadison.com/",
 "aff_upgrade":"https://adultfriendfinder.zendesk.com/hc/en-us/articles/45587413511828-How-do-I-upgrade-my-membership",
 "aff_bill":"https://adultfriendfinder.zendesk.com/hc/en-us/articles/45587306714260-What-shows-on-my-bill-when-I-upgrade",
 "aff_renew":"https://adultfriendfinder.zendesk.com/hc/en-us/articles/45587472858004-What-is-Auto-Renew-and-how-do-I-turn-it-on-off",
 "aff_pay":"https://adultfriendfinder.zendesk.com/hc/en-us/articles/45814641957908-Payment-Options",
 "aff_av":"https://adultfriendfinder.zendesk.com/hc/en-us/articles/45814846072852-Age-Verification",
 "aff_home":"https://adultfriendfinder.com/",
 "fe_majestic":"https://feeld.co/the-app/majestic",
 "fe_help":"https://support.feeld.co/hc/en-gb/articles/9406793654556-Majestic-membership-explained",
 "fe_as":"https://apps.apple.com/us/app/feeld-open-curious-dating/id887914690",
 "fe_delete":"https://support.feeld.co/hc/en-gb/articles/9406766899484-Delete-your-account",
 "fe_home":"https://feeld.co/",
}
D2="2026-11-29"
def F(fid, text, src, kind="official", d=None): return {"id":fid,"text":text,"source":U[src],"source_type":kind,"checked":d or D}
P=[]
def plat(**k): P.append(k)

plat(id="candy-ai",name="Candy AI",category="ai",home="https://candy.ai/",mono="CA",
 tagline="Character-based AI companion site with chat, images, voice and video on a token system.",
 best_for="People who want visual and voice features alongside chat and accept a token budget on top of the subscription.",
 facts=[
 F("price","Premium shown in EUR on 28 Nov 2026 (viewed from Germany): 12 months at €3.99/month, 3 months at €8.99/month, or 1 month at €9.99 for the first month, then €13.99/month.","candy_subs"),
 F("paid","Paid plans include unlimited chat and 100 tokens per month; yearly subscribers receive their 100 tokens monthly, not all at once.","candy_paid"),
 F("plus","Premium Plus lists 330 tokens per month, 20 memory slots, 5 chat clones and 10% bonus tokens on top-ups for quarterly and yearly plans.","candy_plus"),
 F("free","Free users can send up to 5 messages in total (across all characters), create one custom character and generate one image.","candy_free"),
 F("tokens","Tokens pay for image and video generation, creating a custom AI, listening to voice messages, voice calls (beta) and private content packs.","candy_tokens"),
 F("refund","Refunds can generally be requested within 24 hours of payment if no more than 20 tokens were used; only card payments qualify.","candy_refund"),
 F("billing","Card statements show the charge as \"EverAI\".","candy_billing"),
 F("pay","Accepted payment methods include credit and debit cards, cryptocurrency, Apple Pay, Google Pay and bank transfer (Volt, Pix).","candy_pay"),
 F("delete","Accounts can be deleted in Settings (\"Danger Zone\"); some data is kept for legally mandated periods.","candy_delete"),
 F("cancel","Cancelling stops renewals and Premium stays active to the end of the billing period; a refund is a separate request.","candy_cancel"),
 F("scale","The subscription page states \"Trusted by 50M Users\" (self-reported).","candy_subs"),
 ],
 pros=[("Clear published prices and a 24-hour refund window for card payments","price,refund"),("Discreet card descriptor (\"EverAI\")","billing"),("Wide payment choice including crypto and app wallets","pay"),("Self-serve account deletion","delete")],
 cons=[("Free tier is only 5 messages in total","free"),("Images, voice and video draw on a limited token allowance","paid,tokens"),("No official iOS app found in the US App Store","")],
 signals=dict(V1=["price"],V2=None,V3=["price"],V4=["price"],Q1=["tokens"],Q2=["tokens"],Q3=["plus"],Q4=["free"],S1=["delete"],S2=["billing"],S3=None,S4=None,T1=["cancel"],T2=["refund"],T3=None,E1=["price"],E2=None,E3=["free"],C1=None,C2=["scale"]))

plat(id="replika",name="Replika",category="ai",home="https://replika.com/",mono="Re",
 tagline="Long-running AI companion app focused on conversation, with paid tiers for voice, images and memory.",
 best_for="People who mainly want an ongoing conversational companion and a usable free tier.",
 facts=[
 F("plans","Replika offers Free Use plus three paid programs: Pro, Ultra and Platinum. Prices are shown in the app and the relevant store.","replika_choose"),
 F("iap","The US App Store lists in-app price points of $7.99 and $14.99 (monthly items), $49.99 and $69.99 (annual items) and \"Replika Platinum\" at $89.99; Apple does not label which item belongs to which tier.","replika_as","app_store"),
 F("pro","Pro unlocks relationship status, premium activities, selfies, image generation, voice messaging, background calls, daily gems and premium voices.","replika_choose"),
 F("ultra","Ultra adds smarter replies, self-reflections and the ability to save memories and see which are used; it is sold as an annual plan.","replika_ultra"),
 F("refund","No refunds for partial-month periods; subscriptions can be changed or cancelled only through the marketplace where they were bought.","replika_choose"),
 F("delete","Accounts can be deleted in the app or at my.replika.com; deletion is permanent.","replika_delete"),
 F("retention","While an account is open, text history is kept for 24 months and photos, videos and voice messages for 12 months; profile data is deleted within 60 days after the account is deleted.","replika_privacy"),
 F("app","Official iOS app by Luka, Inc., rated 18+ in the US App Store; avatar customization and image generation are listed features.","replika_as","app_store"),
 ],
 pros=[("A free tier that keeps working without paying","plans"),("Published data-retention limits and self-serve deletion","retention,delete"),("Available on iOS and on the web","app,delete")],
 cons=[("Tier prices are not published by Replika itself; store items are unlabeled","plans,iap"),("No refunds for partial periods","refund"),("Ultra memory features are annual-only","ultra")],
 signals=dict(V1=["iap"],V2=["plans"],V3=["iap"],V4=["iap"],Q1=["pro"],Q2=["pro"],Q3=["ultra"],Q4=["app"],S1=["delete"],S2=None,S3=None,S4=["retention"],T1=["refund"],T2=None,T3=None,E1=["delete"],E2=["app"],E3=["plans"],C1=None,C2=None))

plat(id="nomi",name="Nomi",category="ai",home="https://nomi.ai/",mono="No",
 tagline="Memory-focused AI companion app with selfies, voice and group chats.",
 best_for="People who care most about long-term memory and want a daily free allowance before paying.",
 facts=[
 F("iap","US App Store in-app purchases: Standard Plan $15.99, Standard Plan Quarterly $39.99, Standard Plan Yearly $99.99; Launch Plan Monthly $9.99 and Yearly $59.99; credit packs from $4.99 (40 credits) to $99.99 (1,800 credits).","nomi_as","app_store"),
 F("free","Nomi's wiki describes an indefinite free plan with 50 messages per day.","nomi_wiki"),
 F("refund","Payments are non-refundable except at Nomi's discretion; no refunds for unused time, partial months or downgrades.","nomi_refund"),
 F("downgrade","After downgrading to free, one-on-one chats continue, while group chats, video creation, voice messages and calls become read-only.","nomi_refund"),
 F("cancel","Subscriptions renew automatically; cancelling keeps benefits until the end of the period. Cancel where you bought it; deleting the app does not cancel. Web purchases are cancelled in the Subscription tab.","nomi_cancel"),
 F("features","App Store description lists short- and long-term memory, selfies, voice messages, group chat and customizable backstories.","nomi_as","app_store"),
 F("app","iOS app sold by AI GLIMPSE INC, rated 18+ in the US App Store.","nomi_as","app_store"),
 ],
 pros=[("Daily free allowance of 50 messages","free"),("Memory, selfies, voice and group chat in one app","features"),("Monthly, quarterly and yearly options","iap")],
 cons=[("Strict no-refund policy","refund"),("Voice and group features turn read-only after downgrading","downgrade"),("We could not confirm a self-serve account deletion path","")],
 signals=dict(V1=["iap"],V2=["free"],V3=["iap"],V4=["iap"],Q1=["features"],Q2=["features"],Q3=["features"],Q4=["features"],S1=None,S2=None,S3=None,S4=None,T1=["cancel"],T2=None,T3=None,E1=["cancel"],E2=["app"],E3=["free"],C1=None,C2=None))

plat(id="kindroid",name="Kindroid",category="ai",home="https://kindroid.ai/",mono="Ki",
 tagline="Customizable AI companion with long-term memory, voice and video calls and selfies.",
 best_for="People who want deep customization and are ready to pay from the start.",
 facts=[
 F("iap","US App Store in-app purchases: Kindroid Subscription $15.99, 3-month $42.99, yearly $159.99; Ultra add-on $28.99 and MAX add-on $68.99.","kin_as","app_store"),
 F("checkout","Kindroid's docs say the exact price for your country and platform is shown at checkout and buying on the web is usually cheaper than through app stores.","kin_iap"),
 F("trial","New users can get a 3-day trial that needs a payment method and converts to a subscription unless cancelled; an email reminder is sent 1 day before it converts.","kin_subs"),
 F("nofree","There is no ongoing free tier: each person gets one new-account preview, after which the account becomes read-only until subscribing.","kin_subs"),
 F("refund","Refunds are considered case by case; generally all sales are final.","kin_subs"),
 F("cancel","Web subscriptions are managed at Profile > Billing; app store subscriptions through the store.","kin_subs"),
 F("export","Read-only accounts can still view, export and delete their content.","kin_subs"),
 F("features","App Store description lists long-term memory, real-time voice calls, live video calls, AI selfies and fully customizable characters.","kin_as","app_store"),
 F("app","iOS app sold by Beautifully Incorporated, rated 18+ in the US App Store.","kin_as","app_store"),
 ],
 pros=[("Memory, voice calls, video calls and selfies","features"),("Trial reminder email a day before it converts","trial"),("Content can be exported and deleted","export")],
 cons=[("No ongoing free tier","nofree"),("Trial requires a payment method","trial"),("Refunds only at the company's discretion","refund")],
 signals=dict(V1=["iap"],V2=None,V3=["iap"],V4=["iap"],Q1=["features"],Q2=["features"],Q3=["features"],Q4=["features"],S1=["export"],S2=None,S3=None,S4=None,T1=["cancel"],T2=None,T3=["trial"],E1=["cancel"],E2=["app"],E3=["nofree"],C1=None,C2=None))

plat(id="onlyfans",name="OnlyFans",category="fan",home="https://onlyfans.com/",mono="OF",
 tagline="Creator subscription platform where each creator sets their own price, within published limits.",
 best_for="Fans whose favourite creators are already there and who don't mind the brand name on statements.",
 facts=[
 F("price","Creators can set a subscription price between $4.99 and $50 per month, or run a free account; multi-month bundles can cost up to $250.","of_price"),
 F("usd","Prices are shown and charged in USD; payment providers may add conversion fees. A valid payment card is required to pay.","of_pay"),
 F("statement","Card statements show \"OnlyFans\", \"OF\" or \"OnlyFans.com\".","of_statement"),
 F("cancel","All subscriptions are non-refundable; you can unsubscribe on the Following page and keep access until the period ends.","of_cancel"),
 F("trials","Creator free trials do not auto-renew; discounted subscriptions renew at full price unless auto-renew is turned off.","of_trials"),
 F("age","You must provide information to confirm age and identity before opening an account.","of_age"),
 F("delete","Fan accounts can be deleted in Settings; deletion cannot be undone.","of_delete"),
 ],
 pros=[("Published price limits for creator subscriptions","price"),("Free trials don't auto-renew","trials"),("Age and identity checks before account opening","age")],
 cons=[("Statements name OnlyFans","statement"),("Subscriptions are non-refundable","cancel"),("Charged in USD only","usd")],
 signals=dict(V1=["price"],V2=["price"],V3=["price"],V4=["price"],Q1=["price"],Q2=["trials"],Q3=None,Q4=None,S1=["delete"],S2=None,S3=["age"],S4=None,T1=["cancel"],T2=None,T3=["trials"],E1=["delete"],E2=None,E3=None,C1=None,C2=None))

plat(id="fansly",name="Fansly",category="fan",home="https://fansly.com/",mono="Fs",
 tagline="Creator platform with free following, tiered subscriptions and a For You discovery feed.",
 best_for="Fans who like discovering new creators through a feed and want tiered options.",
 facts=[
 F("follow","Following creators is free; subscribing is paid, each creator sets perks and prices, and subscriptions auto-renew unless switched off.","fs_follow"),
 F("tiers","Creators can offer multiple tiers; switching tiers starts the new tier at full price and forfeits remaining time on the old one.","fs_tiers"),
 F("renew","Auto-renew is on by default and can be disabled per subscription; access continues to the end of the period.","fs_renew"),
 F("usd","All purchases and tips are shown and processed in USD.","fs_currency"),
 F("inactive","An inactive status charge may apply if an account has no activity for 12 consecutive months.","fs_inactive"),
 F("av","Age verification through Ondato is required in some countries (for example the UK, Australia and Brazil) and several US states.","fs_av"),
 F("fyp","A personalised For You Page recommends creators beyond the ones you follow.","fs_find"),
 F("collection","Purchased media cannot be downloaded but stays viewable in your Media Collection.","fs_download"),
 ],
 pros=[("Free following before you pay","follow"),("Discovery feed for finding creators","fyp"),("Purchased media stays in your collection","collection")],
 cons=[("Possible inactive status charge after 12 months without activity","inactive"),("Switching tiers forfeits remaining time","tiers"),("USD only","usd")],
 signals=dict(V1=None,V2=["follow"],V3=["follow"],V4=None,Q1=["tiers"],Q2=["follow"],Q3=["collection"],Q4=None,S1=None,S2=None,S3=["av"],S4=None,T1=["renew"],T2=None,T3=None,E1=["follow"],E2=None,E3=["follow"],C1=["fyp"],C2=None))

plat(id="fanvue",name="Fanvue",category="fan",home="https://www.fanvue.com/",mono="Fv",
 tagline="Creator subscription platform that also welcomes labelled AI creators.",
 best_for="Fans who want clear renewal terms, local-currency billing and payment options beyond cards.",
 facts=[
 F("cycle","Subscriptions bill in 30-day cycles and renew automatically unless you cancel; renewal and trial end dates are listed under Settings > Payments & Subscriptions > Manage My Subscriptions. The subscribe pop-up shows the price, renewal cycle and any trial or discount terms.","fv_subs"),
 F("bundles","Some creators offer 3, 6 or 12-month bundles paid upfront at a discount.","fv_subs"),
 F("reminder","Fanvue emails fans 24 hours before a free trial converts to a paid subscription.","fv_subs"),
 F("pricechange","When a creator changes price, fans either opt in to the new price or their auto-renewal is turned off; the price never rises without agreement.","fv_subs"),
 F("currency","Fans are billed in their local currency.","fv_subs"),
 F("pay","Accepted: Visa and Mastercard (credit/debit), Apple Pay, Google Pay, PIX (Brazil) and Wallet credits (top-up by card, Apple Pay or crypto). Not accepted: PayPal, Discover, bank transfers.","fv_pay"),
 F("statement","All charges appear as \"FANVUE\" or \"SHIFT HOLDINGS LTD\", with no creator name.","fv_statement"),
 F("ppv","Pay-per-view purchases stay accessible after a subscription ends unless the creator deletes them.","fv_subs"),
 F("ai","Creator bios can carry an AI label; original AI creators are welcome on the platform.","fv_subs"),
 F("join","Free to join; 18+ only.","fv_home"),
 ],
 pros=[("Price never goes up without your agreement","pricechange"),("Reminder 24 hours before a trial converts","reminder"),("Billed in local currency, several payment options","currency,pay")],
 cons=[("Statements may say \"FANVUE\"","statement"),("No PayPal","pay"),("AI creators sit alongside human creators; check the label","ai")],
 signals=dict(V1=None,V2=None,V3=["cycle"],V4=["bundles"],Q1=["bundles"],Q2=["reminder"],Q3=["ppv"],Q4=["pay"],S1=None,S2=None,S3=None,S4=None,T1=["cycle"],T2=None,T3=["reminder","pricechange"],E1=["join"],E2=None,E3=["join"],C1=None,C2=None))

plat(id="loyalfans",name="LoyalFans",category="fan",home="https://www.loyalfans.com/",mono="LF",
 tagline="Creator subscription site with a separate video store and multi-month bundles.",
 best_for="Fans who also want to buy individual videos, some of them downloadable.",
 facts=[
 F("signup","Fan accounts are free to create; sign-up asks you to confirm you are 18+.","lf_signup"),
 F("sub","A subscription gives 30 days of access to a creator's timeline, including subscriber-only posts as well as free posts.","lf_sub"),
 F("trials","Free trials need a registered card; a 10-cent test charge is made and refunded.","lf_trials"),
 F("bundles","Creators may offer 3, 6 or 12-month bundles that renew for the same length unless cancelled.","lf_trials"),
 F("cancel","Active subscriptions can be cancelled from the subscribed list or the creator's timeline.","lf_cancel"),
 F("store","A video store sells streaming and downloadable clips; not all creators allow downloads.","lf_store"),
 F("av","Visitors in Germany must verify their age; LoyalFans says it does not collect or store identifying information in that process (seen on the homepage from Germany).","lf_home"),
 ],
 pros=[("Free posts visible before subscribing","sub"),("Video store with some downloadable clips","store"),("Bundles for longer access","bundles")],
 cons=[("Free trials need a card on file","trials"),("Little public information on billing descriptors and refunds","")],
 signals=dict(V1=None,V2=["sub"],V3=["sub"],V4=["bundles"],Q1=["bundles"],Q2=["trials"],Q3=["store"],Q4=None,S1=None,S2=None,S3=["av"],S4=["av"],T1=["cancel"],T2=None,T3=None,E1=["signup"],E2=None,E3=["signup"],C1=["store"],C2=None))

plat(id="stripchat",name="Stripchat",category="cam",home="https://stripchat.com/",mono="SC",
 tagline="Live cam site that is free to watch, with tokens for tips and private shows.",
 best_for="Viewers who want free browsing first and privacy options like invisible mode.",
 facts=[
 F("free","Stripchat describes itself as free to use in any browser; tokens are optional.","sc_free"),
 F("tokens","Tokens pay for tips and for Private, Exclusive Private, Spy and Group shows and model albums.","sc_tokens"),
 F("cost","Token packages and prices depend on country and payment method and are shown after clicking the plus button; bigger packages carry bigger discounts.","sc_cost"),
 F("ultimate","Ultimate membership adds invisible mode, anonymous tips, unlimited private messages and stream previews; it can be monthly or annual (annual includes 2 free months) and does not include tokens.","sc_ult"),
 F("refund","Refund requests must arrive within 48 hours of the disputed event; Private shows over 5 minutes are not fully refundable.","sc_refund"),
 F("descriptor","Card charges may appear under Paymentico or another payment provider rather than Stripchat.","sc_paymentico"),
 F("cards","Visa, Mastercard, Maestro, Discover, Diners Club and JCB are accepted, including prepaid and virtual cards.","sc_cards"),
 F("deactivate","Accounts can be deactivated in Settings and Privacy; permanent deletion is a separate process.","sc_delete"),
 F("twofa","Two-factor authentication is available for user accounts.","sc_2fa"),
 ],
 pros=[("Free to watch, tokens optional","free"),("Discreet billing via payment provider names","descriptor"),("Invisible mode and anonymous tips with Ultimate; 2FA","ultimate,twofa")],
 cons=[("Token prices only visible inside your account and vary by country","cost"),("Refund window is short (48 hours)","refund"),("Ultimate costs extra and includes no tokens","ultimate")],
 signals=dict(V1=None,V2=["free"],V3=["tokens"],V4=["ultimate","cost"],Q1=["free"],Q2=["tokens"],Q3=["ultimate"],Q4=["tokens"],S1=["deactivate"],S2=["descriptor"],S3=None,S4=["ultimate","twofa"],T1=["deactivate"],T2=["refund"],T3=None,E1=["free"],E2=None,E3=["free"],C1=None,C2=None))

plat(id="chaturbate",name="Chaturbate",category="cam",home="https://chaturbate.com/",mono="CB",
 tagline="Token-based cam site with an optional Supporter membership and published non-card rates.",
 best_for="Viewers who want published membership pricing and crypto or other non-card payment options.",
 facts=[
 F("supporter","Supporter membership costs $19.95/month and adds an ad-free interface, private messages, anonymous tipping, room previews and a one-time bonus of 200 tokens.","cb_supp"),
 F("pay","Tokens can be bought by Visa, Mastercard or Discover card, cryptocurrency (minimum 250 tokens), wire transfer (minimum $250, credited at $0.08 per token) or certified check/money order (minimum $160).","cb_buy"),
 F("vat","Depending on region, VAT may be included in the token price shown.","cb_vat"),
 F("refund","Billing questions and refunds go to a billing support phone line; refunds related to a broadcaster interaction go through a support ticket. Tips are voluntary.","cb_refund"),
 F("deactivate","Accounts can be disabled from a link on the home page; accounts disabled for more than 120 days cannot be reactivated.","cb_deact"),
 F("cancel","Supporter memberships are managed in My Profile > Memberships, with an email confirming the end date.","cb_supp_cancel"),
 F("av","Visitors from Germany are asked to verify their age (face scan or AgeKey) before entering (observed from Germany).","cb_home"),
 ],
 pros=[("Published Supporter price","supporter"),("Many payment routes including crypto and wire","pay"),("Anonymous tipping with Supporter","supporter")],
 cons=[("Card token package prices not published publicly","pay"),("Refund route is phone or ticket only","refund"),("Our official sources did not confirm free viewing or a discreet billing name","")],
 signals=dict(V1=["supporter","pay"],V2=None,V3=["pay"],V4=None,Q1=None,Q2=["supporter"],Q3=["supporter"],Q4=None,S1=["deactivate"],S2=None,S3=["av"],S4=["supporter"],T1=["cancel"],T2=["refund"],T3=None,E1=["av"],E2=None,E3=None,C1=None,C2=None))

plat(id="livejasmin",name="LiveJasmin",category="cam",home="https://www.livejasmin.com/",mono="LJ",
 tagline="Premium-oriented cam site using credits, with per-second private chat billing.",
 best_for="Viewers who want per-second billing in private chat and a free basic tier to look around.",
 facts=[
 F("basic","Basic membership includes unlimited chat in the Free Chat area.","lj_faq"),
 F("premium","Buying at least 27.99 credits makes you a Premium member with private chat, offline messages and Surprises.","lj_faq"),
 F("persecond","Private chat uses per-second billing.","lj_faq"),
 F("smartbuy","SmartBuy can automatically top up credits when the balance falls to 7 credits (default package 27.99); it can be switched off in settings.","lj_faq"),
 F("pro","Pro Membership has a 30-day free trial, after which it is charged every 30 days unless cancelled; it can be cancelled at any time.","lj_faq"),
 F("descriptor","Transactions appear as JWSbill.com or CCbill.com depending on the payment provider.","lj_faq"),
 F("forget","Members can delete their data via Privacy Settings > \"Forget My Data\".","lj_faq"),
 F("content","Purchased premium photos and videos stay accessible for 90 days.","lj_faq"),
 F("av","Visitors from Germany are told local law requires age verification (observed from Germany).","lj_home"),
 ],
 pros=[("Per-second billing in private chat","persecond"),("Discreet billing names","descriptor"),("Self-serve \"Forget My Data\"","forget")],
 cons=[("Credit prices only visible after login","premium"),("Pro trial auto-charges after 30 days","pro"),("Purchased content expires after 90 days","content")],
 signals=dict(V1=None,V2=["basic"],V3=["premium"],V4=None,Q1=["basic"],Q2=["persecond"],Q3=["pro"],Q4=["content"],S1=["forget"],S2=["descriptor"],S3=["av"],S4=None,T1=["pro"],T2=None,T3=None,E1=["basic"],E2=None,E3=["basic"],C1=None,C2=None))

plat(id="ashley-madison",name="Ashley Madison",category="dating",home="https://www.ashleymadison.com/",mono="AM",
 tagline="Long-running discreet dating site built around credits rather than a flat subscription.",
 best_for="Adults who prioritise discretion tools and are fine with paying per conversation.",
 facts=[
 F("credits","Ashley Madison has no free trials; new members are offered an Introductory Package of 100 credits.","am_free"),
 F("freeperks","Free daily Winks, free daily Private Key requests, unlimited Favorites and access to Discover are included for members.","am_free"),
 F("iap","US App Store in-app purchases include an Introductory Package ($71.99 / $84.99), Premium Package ($104.99 / $120.99), Elite Package ($149.99–$197.99), Ultimate Package ($249.99), a 50 Credit Promo ($14.99) and Ashley Madison Preferred ($32.99).","am_as","app_store"),
 F("descriptor","Card charges use a discreet descriptor that does not mention Ashley Madison; Apple Pay, Google Pay or iTunes may show the name, and banks can override it.","am_billing"),
 F("pay","Accepted: major credit cards (including prepaid), PayPal, Google Pay (US) and money orders (US/Canada); third-party cards are not allowed.","am_billing"),
 F("refunds","Purchases are generally final; there are no refunds for unused subscription time, but cooling-off rights apply where local law provides them.","am_refunds"),
 F("deactivation","Members can choose temporary deactivation or full deletion; deactivated data is kept for 12 months for reactivation.","am_account"),
 F("privacy","The site lists photo encryption, permission-based private image sharing, a stealth mode on iOS and anonymous billing.","am_home"),
 F("operator","Operated by Ruby Life Inc.; the site says it has been running since 2002.","am_home"),
 ],
 pros=[("Strong discretion tools: private photos, stealth mode on iOS","privacy"),("Discreet billing descriptor","descriptor"),("Some free daily interactions","freeperks")],
 cons=[("No free trial; credit packages are expensive in the App Store","credits,iap"),("Purchases generally non-refundable","refunds"),("Messaging runs on credits","credits")],
 signals=dict(V1=["iap"],V2=["freeperks"],V3=["iap"],V4=["iap"],Q1=["freeperks"],Q2=None,Q3=["privacy"],Q4=None,S1=["deactivation"],S2=["descriptor"],S3=None,S4=["privacy"],T1=["refunds"],T2=["refunds"],T3=None,E1=["pay"],E2=["iap"],E3=["freeperks"],C1=["freeperks"],C2=None))

plat(id="adultfriendfinder",name="AdultFriendFinder",category="dating",home="https://adultfriendfinder.com/",mono="AF",
 tagline="Adult social and dating network with 1, 3 and 12-month Gold memberships.",
 best_for="Adults who want an explicit-friendly community and flexible payment methods.",
 facts=[
 F("gold","There are three starter Gold packages: 1 month, 3 months and 12 months; prices are shown on the order page.","aff_upgrade"),
 F("descriptor","Orders are billed as \"FFNHelp.com*FRIENDF\".","aff_bill"),
 F("renew","Auto-renew can be paused for 1, 2 or 3 months or cancelled in Billing History & Credit Card Info.","aff_renew"),
 F("pay","Payment options include credit cards (Visa, Mastercard, Discover), checking account (US), direct debit, gift cards, cash/check/money order and SMS.","aff_pay"),
 F("av","Where the law requires it, age is verified through Yoti (selfie age estimation or ID); members can also verify voluntarily for a verified badge.","aff_av"),
 F("join","Sign-up is free; the homepage states adults 18+ only and discreet billing.","aff_home"),
 ],
 pros=[("Neutral-sounding billing descriptor","descriptor"),("Auto-renew can be paused, not only cancelled","renew"),("Many payment methods","pay")],
 cons=[("Prices only visible on the order page","gold"),("We could not verify free features, refunds or account deletion from official pages","")],
 signals=dict(V1=None,V2=None,V3=["gold"],V4=["gold"],Q1=None,Q2=None,Q3=None,Q4=None,S1=None,S2=["descriptor"],S3=["av"],S4=None,T1=["renew"],T2=None,T3=["renew"],E1=["join"],E2=None,E3=["join"],C1=None,C2=None))

plat(id="feeld",name="Feeld",category="dating",home="https://feeld.co/",mono="Fe",
 tagline="App for open-minded and non-monogamous dating, free to use with a Majestic upgrade.",
 best_for="Singles and couples exploring open or non-traditional relationships who want privacy features.",
 facts=[
 F("free","Feeld is free to download and use; Majestic is the only paid membership.","fe_help"),
 F("iap","US App Store: Majestic Membership $29.99 for 30 days, $49.99 for 90 days, $149.99 for 1 year; single Ping $2.99.","fe_as","app_store"),
 F("majestic","Majestic adds unlimited likes, seeing who liked you, incognito mode and more.","fe_help"),
 F("privacy","Chat images cannot be screenshotted; incognito hides your profile in the feed; photo timers and view-once videos are available.","fe_home"),
 F("adfree","Feeld says it is always ad-free.","fe_home"),
 F("delete","Accounts can be deleted in the app under Settings > App Settings; deleting does not cancel a Majestic subscription bought through an app store.","fe_delete"),
 F("scale","The homepage claims \"14M+ people\" (self-reported).","fe_home"),
 F("app","iOS app by Feeld Ltd, rated 18+ in the US App Store.","fe_as","app_store"),
 ],
 pros=[("Core features are free","free"),("Screenshot protection, incognito and photo timers","privacy"),("Ad-free","adfree")],
 cons=[("Majestic is pricey on a 30-day basis","iap"),("Deleting the account doesn't cancel Majestic","delete")],
 signals=dict(V1=["iap"],V2=["free"],V3=["iap"],V4=["iap"],Q1=["free"],Q2=["majestic"],Q3=["privacy"],Q4=["free"],S1=["delete"],S2=None,S3=None,S4=["privacy"],T1=["delete"],T2=None,T3=None,E1=None,E2=["app"],E3=["free"],C1=["majestic"],C2=["scale"]))

CRIT=[("value","Value & pricing",25,["V1","V2","V3","V4"]),("quality","Product quality",20,["Q1","Q2","Q3","Q4"]),
 ("safety","Safety & privacy",20,["S1","S2","S3","S4"]),("trust","Trust & support",15,["T1","T2","T3"]),
 ("ease","Ease of use",10,["E1","E2","E3"]),("community","Community & activity",10,["C1","C2"])]
SIG={"V1":"Prices visible before signing up (official page or app store)","V2":"Ongoing free use without paying","V3":"Monthly or pay-as-you-go option","V4":"Longer plan, bundle or bulk discount",
 "S1":"Documented self-serve account deletion or deactivation","S2":"Discreet billing descriptor documented","S3":"Age assurance beyond a checkbox documented or observed","S4":"Extra privacy controls documented (e.g. incognito, anonymous tips, 2FA, retention limits)",
 "T1":"Documented self-serve cancellation","T2":"Documented refund window or refund route","T3":"Renewal safeguards (trial reminders, non-renewing trials, price-change opt-in)",
 "E1":"Works in a web browser","E2":"Official iOS app","E3":"Free account creation",
 "C1":"Documented discovery or community feature","C2":"Publishes a size figure (self-reported)"}
QSIG={"ai":{"Q1":"Voice features","Q2":"Image or selfie generation","Q3":"Long-term memory features","Q4":"Character customization"},
 "fan":{"Q1":"Tiers or multi-month bundles","Q2":"Free trials or promos with clear terms","Q3":"Purchased content stays accessible","Q4":"Payment options beyond cards"},
 "cam":{"Q1":"Free viewing documented","Q2":"Paid private or interactive shows","Q3":"Membership with extra features","Q4":"Purchasable recorded content"},
 "dating":{"Q1":"Meaningful free features","Q2":"Matching tools (e.g. see who liked you)","Q3":"Private photo controls","Q4":"Inclusive relationship options"}}
# dating Q4 evidence
P[[p["id"] for p in P].index("ashley-madison")]["facts"].append(F("inclusive","The site addresses singles, open relationships, polyamory and ethical non-monogamy as well as married members.","am_home"))
P[[p["id"] for p in P].index("ashley-madison")]["signals"]["Q4"]=["inclusive"]

# ---- Re-verification and additions, 2026-11-29 (raw2/) ----
U.update({
 "candy_terms":"https://candy.ai/terms-of-service",
 "candy_cancel_how":"https://everai.zendesk.com/hc/en-us/articles/31412787067289-How-do-I-cancel-my-subscription",
 "candy_pause":"https://everai.zendesk.com/hc/en-us/articles/58410808564633-Can-I-pause-my-subscription",
 "candy_afterfree":"https://everai.zendesk.com/hc/en-us/articles/61543100180121-Do-I-lose-my-content-and-tokens-after-I-cancel-my-subscription-and-my-account-goes-back-to-the-Free-service",
 "candy_runout":"https://everai.zendesk.com/hc/en-us/articles/44222011761305-What-if-I-run-out-of-tokens-before-the-end-of-the-month",
 "candy_proactive":"https://everai.zendesk.com/hc/en-us/articles/61541831061145-Why-does-my-AI-proactively-send-photos-voice-notes-and-videos-even-if-I-didn-t-request-them",
 "candy_persona":"https://everai.zendesk.com/hc/en-us/articles/64284894876313-What-is-Create-Your-Persona",
 "candy_recover":"https://everai.zendesk.com/hc/en-us/articles/59631283142041-Can-I-recover-accidentally-deleted-conversations",
 "candy_delmedia":"https://everai.zendesk.com/hc/en-us/articles/64284254089497-How-can-I-delete-images-and-videos-I-generated",
 "candy_delcharge":"https://everai.zendesk.com/hc/en-us/articles/48427415348761-I-ve-deleted-my-account-Why-do-you-keep-on-charging-me",
 "candy_lang":"https://everai.zendesk.com/hc/en-us/articles/59118716494233-Can-Candy-ai-be-used-in-Japanese-or-French",
 "sc_av":"https://support.stripchat.com/hc/en-us/articles/52485210391185-How-to-complete-age-verification",
 "sc_buy":"https://support.stripchat.com/hc/en-us/articles/4410727944977-How-to-buy-Stripchat-tokens-purchase-guide",
 "sc_giveaway":"https://support.stripchat.com/hc/en-us/articles/4410727906577-I-did-not-receive-free-tokens-token-giveaway-when-I-signed-up",
 "sc_pchat":"https://support.stripchat.com/hc/en-us/articles/53400881352209-How-does-Private-chat-with-models-work",
 "sc_vr":"https://support.stripchat.com/hc/en-us/articles/15270406972945-How-to-enjoy-VR-on-our-platform",
 "sc_ultpromo":"https://support.stripchat.com/hc/en-us/articles/4410734480913-Ultimate-Subscription-Promotion",
 "sc_disc":"https://support.stripchat.com/hc/en-us/articles/50548484955793-Do-you-offer-token-discounts",
 "sc_signup":"https://support.stripchat.com/hc/en-us/articles/4410734571537-How-can-I-create-a-user-account",
 "fv_refund":"https://help.fanvue.com/en/articles/7860540-can-i-get-a-refund",
 "fv_cancel":"https://help.fanvue.com/en/articles/7860541-how-do-i-cancel-a-subscription",
 "fv_anon":"https://help.fanvue.com/en/articles/7860544-can-i-be-an-anonymous-fan-on-fanvue",
 "fv_aidetect":"https://help.fanvue.com/en/articles/14290142-how-do-i-know-if-a-creator-is-ai",
 "fv_delete":"https://help.fanvue.com/en/articles/14186002-how-to-edit-or-delete-my-fan-account",
 "fv_av":"https://help.fanvue.com/en/articles/14184584-age-verification-on-fanvue",
 "fv_subprice":"https://help.fanvue.com/en/articles/7860744-how-do-i-set-or-change-my-subscription-price",
 "fv_vat":"https://help.fanvue.com/en/articles/7860519-vat-for-fans-what-it-is-and-when-you-pay-it",
 "fv_2fa":"https://help.fanvue.com/en/articles/17505253-two-factor-authentication-2fa",
 "fs_refund":"https://help.fansly.com/en/articles/10544590-requesting-a-refund",
 "fs_dispute":"https://help.fansly.com/en/articles/12314588-disputing-a-transaction",
 "fs_deals":"https://help.fansly.com/en/articles/12314521-special-subscription-deals",
 "fs_secure":"https://help.fansly.com/en/articles/10544579-is-my-account-information-secure",
 "fs_length":"https://help.fansly.com/en/articles/12314425-how-long-does-a-subscription-last",
 "fs_purchased":"https://help.fansly.com/en/articles/12314594-my-purchased-content",
})
def PL(pid): return P[[x["id"] for x in P].index(pid)]
def addf(pid, *fs): PL(pid)["facts"].extend(fs)
def setf(pid, fid, text): next(f for f in PL(pid)["facts"] if f["id"]==fid)["text"]=text
def sig(pid, **kw): PL(pid)["signals"].update(kw)

addf("candy-ai",
 F("operator","Candy AI is operated by EverAI Limited, registered in Malta under company number C107181.","candy_terms",d=D2),
 F("cancelhow","You cancel under My Profile > Settings > Unsubscribe.","candy_cancel_how",d=D2),
 F("nopause","Subscriptions cannot be paused, only cancelled.","candy_pause",d=D2),
 F("euwithdraw","EU and UK residents may withdraw within 14 days of the first purchase; the refund is reduced in proportion to what was already used, and the right does not apply to renewals.","candy_terms",d=D2),
 F("tokenrefund","Separately bought token packages can be refunded only within 24 hours, only if unused and only for card payments.","candy_terms",d=D2),
 F("tokensterms","The Terms of Service say unused tokens expire when a cancelled subscription ends and do not carry over to a new subscription.","candy_terms",d=D2),
 F("tokenshelp","A help-center article says cancelling does not delete your token balance, which stays on the account but is hidden while you are on the free plan.","candy_afterfree",d=D2),
 F("topup","Extra tokens can be bought at any time from the tokens page.","candy_runout",d=D2),
 F("proactive","Characters in \"Realistic\" chat mode can send photos, voice notes and videos without being asked; this can be switched off in the chat.","candy_proactive",d=D2),
 F("persona","\"Create Your Persona\" lets you describe yourself so characters refer to you consistently.","candy_persona",d=D2),
 F("norecover","Deleted conversations cannot be recovered.","candy_recover",d=D2),
 F("delmedia","Generated images and videos can be deleted one by one from the Collection.","candy_delmedia",d=D2),
 F("delcancel","Deleting the account before the renewal date also cancels an active subscription.","candy_delcharge",d=D2),
 F("langs","The site officially supports English and French.","candy_lang",d=D2),
)
setf("candy-ai","price","Premium shown in EUR on 1 Dec 2026 (viewed from Germany): 12 months at €3.99/month, 3 months at €8.99/month, or 1 month at €9.99 for the first month, then €13.99/month.")
PL("candy-ai")["cons"]=[("Free tier is only 5 messages in total","free"),("Images, voice and video draw on a limited token allowance","paid,tokens"),("Terms and help center disagree on whether unused tokens survive cancellation","tokensterms,tokenshelp"),("No official iOS app found in the US App Store","")]

addf("stripchat",
 F("av","Where local law requires it, explicit content stays blurred until you verify your age by video selfie, ID or another method through a partner; Stripchat says it receives only the pass result.","sc_av",d=D2),
 F("paymethods","Depending on country, tokens can be bought by card, PayPal, paysafecard, Alipay/UPI, Sofort, mobile billing, gift cards or cryptocurrency.","sc_buy",d=D2),
 F("packages","Package sizes depend on your location and personal offers, and prices can vary by payment method.","sc_buy",d=D2),
 F("giveaway","Every hour 50 free tokens go to 10 users with a verified email who join the giveaway; prizes must be claimed within 10 minutes.","sc_giveaway",d=D2),
 F("pchat","Private chat is available during a Private show; with Ultimate you can message any model at any time.","sc_pchat",d=D2),
 F("vr","VR streams run in a headset's own browser at vr.stripchat.com; Meta Quest headsets and Apple Vision Pro are among the recommended devices.","sc_vr",d=D2),
 F("ultpromo","Some card-paid token packages include 7 free days of Ultimate for users who never had it.","sc_ultpromo",d=D2),
 F("nocoupons","Stripchat does not issue discount coupons; eligible discounts appear in your account and seasonal promotions are announced by email.","sc_disc",d=D2),
 F("signup","Creating an account is free; a single-use password is emailed at sign-up.","sc_signup",d=D2),
 F("tiprefund","Tips are refunded only if there was a clear agreement on the request and amount, and Spy shows are not covered by the refund policy.","sc_refund",d=D2),
)
sig("stripchat", S3=["av"], E3=["signup"], Q4=["tokens"], C1=None)

addf("fanvue",
 F("refund","Payments are generally non-refundable, but Fanvue reviews cases such as double charges, content you could not access, content clearly different from its description or an undelivered custom request, and replies within 5 business days.","fv_refund",d=D2),
 F("norefund","Not refundable: renewals you did not cancel in time, trials that converted, tips, pay-per-view you accessed, and subscriptions to creators whose AI label was visible when you subscribed.","fv_refund",d=D2),
 F("chargeback","Fanvue says raising a chargeback with your bank leads to the account being banned.","fv_refund",d=D2),
 F("cancel","Cancel in Settings > Payments & Subscriptions > Manage My Subscriptions, by the day before renewal; access continues to the end of the paid period.","fv_cancel",d=D2),
 F("anon","Fans get a random username and display name and never need a real name or photo; creators cannot see your email, card details or purchase history.","fv_anon",d=D2),
 F("aitag","Every AI creator must show an AI tag in their bio, and every creator account, AI ones included, is tied to a verified person.","fv_aidetect",d=D2),
 F("delete","Fan accounts can be deleted in Settings > Account; active subscriptions end immediately and you have 30 days to request a copy of your data.","fv_delete",d=D2),
 F("av","Age checks use an Ondato selfie (sometimes an ID) when you first view adult content in places that require it, currently including the UK, France, Germany, Italy, Ireland, Australia and some US states; Fanvue keeps only the result and date.","fv_av",d=D2),
 F("vat","VAT or sales tax is added depending on where you live and shown before you pay; Fanvue's UK example turns a $10.00 price into $12.04 with a $0.20 transaction fee and 20% VAT.","fv_vat",d=D2),
 F("twofa","Optional two-factor authentication with an authenticator app.","fv_2fa",d=D2),
)
sig("fanvue", S1=["delete"], S3=["av"], S4=["anon","twofa"], T1=["cancel"], T2=["refund"])
PL("fanvue")["pros"]=[("Price never goes up without your agreement","pricechange"),("Reminder 24 hours before a trial converts","reminder"),("Anonymous fan profiles, optional 2FA","anon,twofa"),("Billed in local currency, several payment options","currency,pay")]
PL("fanvue")["cons"]=[("Mostly non-refundable; refunds are case-by-case","refund,norefund"),("Transaction fee and VAT can be added on top of the creator's price","vat"),("PayPal listed only for tips, paid posts and messages and Wallet top-ups","pay"),("AI creators sit alongside human creators; check the AI tag","aitag")]

setf("fansly","inactive","An inactive status charge of $5 a month may be applied if your account has no activity for 12 consecutive months. The fee is deducted only from your Fansly Wallet, not from your saved payment method, and repeats monthly until the balance reaches $0 or you log back in.")
setf("fansly","av","Age verification through Ondato (live selfie, sometimes ID) is required in the UK, Australia, Brazil and Germany and in several US states; Fansly receives only the confirmation.")
addf("fansly",
 F("refund","Purchases are generally final; a subscription may be refunded to your Fansly balance if a creator fails to deliver promised content and blocks you, and other cases can be sent to support for case-by-case review.","fs_refund",d=D2),
 F("dispute","To dispute a charge, email support with the transaction ID, date, amount and evidence; Fansly reviews each case.","fs_dispute",d=D2),
 F("deals","Creators can offer first-month promotions, private discount codes and multi-month plans paid upfront; promotions show the regular price that follows.","fs_deals",d=D2),
 F("nostore","Fansly says your payment details are not stored on Fansly and payments go through third-party processors; 2FA with an authenticator app is available.","fs_secure",d=D2),
 F("length","Most subscriptions run from calendar day to calendar day; the end date is shown at checkout and on your Subscriptions page.","fs_length",d=D2),
 F("tipcontent","Media bought directly stays in your Purchases collection; content received in return for a tip may not stay available.","fs_purchased",d=D2),
)
sig("fansly", V4=["deals"], Q2=["deals"], S4=["nostore"], T2=["refund"])
PL("fansly")["cons"]=[("Possible $5 monthly inactive fee taken from your wallet","inactive"),("Switching tiers forfeits remaining time","tiers"),("USD only","usd"),("Most purchases are final","refund")]

setf("kindroid","nofree","There is no ongoing free tier: each person gets one new-account preview (50 messages, or 15 in some regions, 5 selfies, 5,000 audio credits and up to 2 Kindroids), after which the account becomes read-only until subscribing.")


# ---- Overnight batch 2, 2026-11-29 (sources re-read into /workspace/adult-reviews/overnight/raw/) ----
U.update({
 "of_renew":"https://onlyfans.com/help/258/263/266",
 "of_subscribe":"https://onlyfans.com/help/258/263/265",
 "of_download":"https://onlyfans.com/help/258/263/271",
 "of_tip":"https://onlyfans.com/help/258/272/274",
 "of_wallet":"https://onlyfans.com/help/258/272/277",
 "of_limits":"https://onlyfans.com/help/258/272/278",
 "of_tax":"https://onlyfans.com/help/258/272/279",
 "of_juris":"https://onlyfans.com/help/258/272/280",
 "of_refund":"https://onlyfans.com/help/258/282/285",
 "replika_pro":"https://help.replika.com/hc/en-us/articles/360032500052-What-is-Replika-Pro",
 "cb_tickets":"https://support.chaturbate.com/hc/en-us/articles/360035585012-How-do-I-buy-tickets-to-a-show",
 "cb_fanclub":"https://support.chaturbate.com/hc/en-us/articles/360037110472-How-do-I-cancel-a-fan-club-membership",
 "cb_mobile":"https://support.chaturbate.com/hc/en-us/articles/360036142412-Can-I-view-the-site-on-a-mobile-device",
 "aff_free":"https://adultfriendfinder.zendesk.com/hc/en-us/articles/45015961031316-Is-membership-really-free",
 "aff_close":"https://adultfriendfinder.zendesk.com/hc/en-us/articles/45586799141140-Closing-Account",
 "aff_privacy":"https://adultfriendfinder.zendesk.com/hc/en-us/articles/45586600692500-Privacy-Preferences",
 "aff_billq":"https://adultfriendfinder.zendesk.com/hc/en-us/articles/45814575349268-I-have-a-question-about-my-bill",
 "am_using":"https://help.ashleymadison.com/en/articles/267073-using-ashley-madison",
})
addf("onlyfans",
 F("renew","Subscriptions renew automatically unless you switch off auto-renew, the subscription was a free trial, a payment was declined or the creator raised the price.","of_renew",d=D2),
 F("subscribe","To subscribe you need a verified email and a valid payment card; subscribing to a free creator account costs nothing.","of_subscribe",d=D2),
 F("tiplimit","New users can tip up to $100 at a time, rising to $200 after 4 months; new users can spend up to $500 a day, with higher limits for long-standing accounts in good standing.","of_tip",d=D2),
 F("limits","Payment limits are set automatically; to change them you email OnlyFans support.","of_limits",d=D2),
 F("wallet","A Wallet can be topped up and used for subscriptions, tips and paid messages, and optionally as the main payment method for renewals.","of_wallet",d=D2),
 F("tax","Depending on where you live, sales or indirect tax is added to subscription and pay-per-view prices; the total is shown before you confirm.","of_tax",d=D2),
 F("juris","In some places an extra jurisdiction charge applies; it is also shown before you confirm.","of_juris",d=D2),
 F("refund","Subscriptions, tips, streams, paid posts and paid messages are non-refundable unless the Terms of Service were violated; such cases go to support by email.","of_refund",d=D2),
 F("nodownload","Downloading or copying content is not allowed; pay-per-view content stays available until you have finished viewing it.","of_download",d=D2),
)
sig("onlyfans", T2=["refund"], T3=["trials","renew"])
PL("onlyfans")["pros"]=[("Published price limits for creator subscriptions","price"),("Free trials don't auto-renew; a price rise stops auto-renewal","trials,renew"),("Taxes and extra charges shown before you pay","tax,juris"),("Age and identity checks before account opening","age")]
PL("onlyfans")["cons"]=[("Statements name OnlyFans","statement"),("Non-refundable except for Terms of Service violations","refund"),("Charged in USD only","usd"),("Tax and a jurisdiction charge can be added on top","tax,juris")]

addf("replika",
 F("prodetail","Replika Pro lets you set the relationship status to Romantic Partner, unblurs romantic selfies, and adds voice messages, background calls, roleplay in voice and AR calls and premium voices.","replika_pro",d=D2),
)
addf("chaturbate",
 F("tickets","Some broadcasters sell tickets to shows, paid by tipping the requested number of tokens; once the show starts it is hidden from everyone without a ticket.","cb_tickets",d=D2),
 F("fanclub","Fan club memberships are cancelled under My Profile > Memberships, with a confirmation email showing when access ends.","cb_fanclub",d=D2),
 F("mobile","The site works on mobile devices: you can watch, hear sound, tip and chat.","cb_mobile",d=D2),
)
addf("adultfriendfinder",
 F("free","Standard membership is free and includes blogs, interest groups, member stories, contests and live model shows and chats; paid upgrades unlock full access.","aff_free",d=D2),
 F("close","Under Settings > Close Account you can hide your profile or delete the account by confirming with your password.","aff_close",d=D2),
 F("privacy","Privacy Preferences control your profile's visibility to guests and search engines, whether others see that you viewed their profile, and the use of your photos in newsletters and social media.","aff_privacy",d=D2),
 F("billphone","Billing questions go to a toll-free phone line (US and Canada only).","aff_billq",d=D2),
)
sig("adultfriendfinder", V2=["free"], Q1=["free"], C1=["free"], S1=["close"], S4=["privacy"])
PL("adultfriendfinder")["pros"]=[("Free standard membership with groups, blogs and live shows","free"),("Neutral-sounding billing descriptor","descriptor"),("Auto-renew can be paused, not only cancelled","renew"),("Detailed privacy settings and self-serve deletion","privacy,close")]
PL("adultfriendfinder")["cons"]=[("Gold prices only visible on the order page","gold"),("No refund policy found on official help pages",""),("Billing help by phone only for the US and Canada","billphone")]

setf("ashley-madison","iap","US App Store in-app purchases (top items listed on 29 Nov 2026): Introductory Package at $41.99, $69.99, $71.99, $84.99, $89.99 or $93.99; Premium Package at $99.99, $104.99 or $120.99; Mobile Access $19.99. Apple does not show how many credits each item contains.")
for _f in PL("ashley-madison")["facts"]:
    if _f["id"]=="iap": _f["checked"]=D2
addf("ashley-madison",
 F("creditsuse","Membership is free, but credits are needed to send messages, Winks and Private Key requests beyond the free daily ones; after a first message, further non-priority messages to the same member are free.","am_using",d=D2),
 F("priority","Priority Messages (boosted delivery with a read receipt) cost credits and are switched on by default; this can be changed.","am_using",d=D2),
 F("topup","Auto-Credit Top-Up refills credits when the balance drops to 12 or fewer, using the most recent package bought (the 200-credit package if that was the 100-credit introductory one).","am_using",d=D2),
 F("collect","A Collect Message lets the recipient pay the credits to read and reply, if they accept.","am_using",d=D2),
 F("refunddetail","App Store purchases are refunded only through Apple; e-Transfers and money orders are non-refundable; where a statutory cooling-off period applies, a prorated refund goes back to a refundable payment method such as a card.","am_refunds",d=D2),
)
PL("ashley-madison")["cons"]=[("No free trial; messaging runs on credits","credits,creditsuse"),("Priority Messages cost extra and are on by default","priority"),("Auto-Credit Top-Up can buy credits automatically","topup"),("Purchases generally non-refundable outside cooling-off rights","refunds,refunddetail")]

# Re-read on 2026-11-29 with unchanged wording (overnight/raw): mark those facts as checked today.
_reread={"of_price","of_pay","of_statement","of_cancel","of_trials","of_age","of_delete","replika_choose","replika_ultra","replika_delete","replika_privacy","replika_as",
 "fs_follow","fs_tiers","fs_renew","fs_currency","fs_inactive","fs_av","fs_find","fs_download","cb_supp","cb_buy","cb_vat","cb_refund","cb_deact","cb_supp_cancel","cb_home",
 "am_free","am_billing","am_refunds","am_account","am_home","aff_upgrade","aff_bill","aff_renew","aff_pay","aff_av","aff_home",
 "sc_free","sc_tokens","sc_cost","sc_ult","sc_refund","sc_paymentico","sc_cards","sc_delete","sc_2fa",
 "candy_subs","candy_paid","candy_plus","candy_free","candy_tokens","candy_refund","candy_billing","candy_pay","candy_delete","candy_cancel"}
_rr={U[k] for k in _reread if k in U}
for _p in P:
    for _f in _p["facts"]:
        if _f["source"] in _rr: _f["checked"]=D2

# Facts for pages about services we do not rate (no score, no CTA): src/data/extra_facts.json
def setx(k, fid, text): next(f for f in EXTRA[k]["facts"] if f["id"]==fid)["text"]=text
EXTRA={"character-ai":{"name":"Character.AI","home":"https://character.ai/","facts":[
 {"id":"free","text":"Character.AI says it offers free, unlimited messaging to all users.","source":"https://support.character.ai/hc/en-us/articles/55845963766555-C-ai-FAQ"},
 {"id":"plus","text":"c.ai+ adds skipping waiting rooms, faster replies (about 2–3x), a members' community channel and a badge; the help page says reply content is the same as on the free plan.","source":"https://support.character.ai/hc/en-us/articles/55845963766555-C-ai-FAQ"},
 {"id":"pay","text":"c.ai+ can be paid by credit card, Apple Pay or Google Pay and cancelled from your profile.","source":"https://support.character.ai/hc/en-us/articles/55845963766555-C-ai-FAQ"},
 {"id":"lite","text":"(c.ai) lite sits between free and c.ai+: a daily amount of premium chat-style messages, fewer ads, 30 memory pins instead of 15 and chat customization; c.ai+ has no ads and unlimited premium chats.","source":"https://support.character.ai/hc/en-us/articles/56173313531675-About-c-ai-lite"},
 {"id":"iap","text":"US App Store in-app purchases: Character.AI+ at $9.99 and $94.99, Character.AI Lite at $4.99, Charms packs from $0.99 to $99.99.","source":"https://apps.apple.com/us/app/character-ai-chat-talk-text/id1671705818"},
 {"id":"app","text":"The iOS app is sold by Character Technologies, Inc. and rated 18+ in the US App Store.","source":"https://apps.apple.com/us/app/character-ai-chat-talk-text/id1671705818"},
 {"id":"nsfw","text":"Pornographic content is against Character.AI's terms of service, and the help center says it will not be supported in the future.","source":"https://support.character.ai/hc/en-us/articles/15063955587611-What-about-NSFW"},
 {"id":"memory","text":"Characters have a limited conversation context, so they can appear to forget things not mentioned recently.","source":"https://support.character.ai/hc/en-us/articles/15063870278171-Why-do-Characters-forget-things"},
 {"id":"export","text":"You can export your data and chats from Profile settings on the web and in the app.","source":"https://support.character.ai/hc/en-us/articles/30299431702555-How-do-I-export-all-my-data-How-can-I-export-my-chats"},
]}}
EXTRA["camsoda"]={"name":"CamSoda","home":"https://www.camsoda.com/","facts":[
 {"id":"ageverify","text":"Where local law requires it, CamSoda shows a censored site until you verify your age; methods, which vary by location, are a free credit-card check, Fast Face Scan, ID check, Yoti Digital ID or a Live ID Check with an agent. CamSoda says it does not keep ID documents or face scans once verification is complete.","source":"https://camsoda.zendesk.com/hc/en-us/articles/58469607788947-Age-Verification-Requirements-Methods-Troubleshooting"},
 {"id":"premium","text":"Basic membership is free. CamSoda Premium costs $19.95 a month, renews monthly until cancelled and adds ad-free browsing, private messaging, adding friends, invisible mode, tip volume control and a one-time bonus of 200 free tokens.","source":"https://camsoda.zendesk.com/hc/en-us/articles/58469536529171-Membership-Upgrading-to-Premium-Membership-Benefits"},
 {"id":"packs","text":"Tokens are bought by choosing a package in the Add Tokens window. Some packages include bonus tokens already counted in the advertised amount, for example 200 tokens (5% bonus), 550 tokens (17% bonus) and 800 tokens (20% bonus).","source":"https://camsoda.zendesk.com/hc/en-us/articles/58469543166611-Billing-Purchasing-Tokens-Accepted-Payment-Methods-Declined-Purchases"},
 {"id":"pay","text":"Payment options include most major credit and debit cards, PayPal, cryptocurrency, money orders and US retail gift cards, depending on account and region; checks and Cash App are not accepted. Crypto and gift-card purchases can take up to 24 hours to arrive.","source":"https://camsoda.zendesk.com/hc/en-us/articles/58469543166611-Billing-Purchasing-Tokens-Accepted-Payment-Methods-Declined-Purchases"},
 {"id":"refund","text":"Requests for a money refund on token purchases, including unused tokens, are reviewed case by case by customer support; approval is not guaranteed.","source":"https://camsoda.zendesk.com/hc/en-us/articles/58663471785107-Monetary-Refunds-Token-Purchases-Unused-Tokens-Money-Back"},
 {"id":"cancel","text":"Premium is cancelled under Membership Settings > Cancel Membership; the perks stay active until the subscription expires, and a confirmation email is sent.","source":"https://camsoda.zendesk.com/hc/en-us/articles/58469543680787-Membership-Canceling-Premium-or-Fan-Club-Subscriptions"},
]}
# CamSoda's old token-package article (47005742992915) now returns 404 and the new help center publishes no package prices: the "packages" fact was dropped on 2027-01-01.
for _k,_e in EXTRA.items():
    for _f in _e["facts"]: _f.setdefault("checked",D2)
setx("character-ai","iap","US App Store in-app purchases: Character.AI+ at $9.99 and $94.99, Character.AI Lite at $4.99 and $2.49, Charms packs from $0.99 to $99.99.")
D4="2027-01-01"
_V4=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"verified_2027-01-01.json")))
_vx={tuple(k) for k in _V4["extra"]}
for _k,_e in EXTRA.items():
    for _f in _e["facts"]:
        if (_k,_f["id"]) in _vx: _f["checked"]=D4
json.dump(EXTRA,open(f"{OUT}/src/data/extra_facts.json","w"),indent=2,ensure_ascii=False); open(f"{OUT}/src/data/extra_facts.json","a").write("\n")
with open(f"{OUT}/docs/extra-facts.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["service","fact_id","fact","source_url","checked"])
    for k,e in EXTRA.items():
        for x in e["facts"]: w.writerow([k,x["id"],x["text"],x["source"],x["checked"]])

# Facts whose source page was re-read on 2026-11-29 get that check date.
import glob
_today={l.split("URL: ",1)[1].strip() for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),"raw2","*.txt")) for l in open(f).read().splitlines()[:1] if l.startswith("URL: ")}
for _p in P:
    for _f in _p["facts"]:
        if _f["source"] in _today: _f["checked"]=D2
    _p["checked"]=max(_f["checked"] for _f in _p["facts"])

PL("fanvue")["facts"].append(F("subprice","Creators can set a monthly subscription price from $3.99 to $100, and can also sell subscriptions in bundles.","fv_subprice",d="2026-12-01"))
# Monthly refresh 2026-12-01: facts re-read against their source today with unchanged content (see tools/verified_2026-12-01.json).
D3="2026-12-01"
_v={tuple(k) for k in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"verified_2026-12-01.json")))}
for _p in P:
    for _f in _p["facts"]:
        if (_p["id"],_f["id"]) in _v: _f["checked"]=D3
    _p["checked"]=max(_f["checked"] for _f in _p["facts"])

# Facts added by hand on 2026-12-06 (tools/facts_2026-12-06.json), now authored here so build_data.py stays the source of truth.
U.update({"am_gplay":"https://play.google.com/store/apps/details?id=com.ashleymadison.mobile&hl=en_US",
 "am_settlement":"https://ag.ny.gov/press-release/2016/ag-schneiderman-announces-175-million-settlement-owner-ashleymadisoncom-joint"})
addf("ashley-madison",
 F("appstore","The US App Store lists the Ashley Madison app as free with in-app purchases, rated 18+, with 4.1 stars from 79K ratings (read 6 Dec 2026). The listing names Discreet Match, Stealth Mode for iOS, private photo masking, discreet billing, profile verification and report and block tools.","am_as",d="2026-12-06"),
 F("gplay","Google Play lists the Ashley Madison app as free with in-app purchases, rated 18+ (USK), with 2.3 stars from 21.4K reviews and 1M+ downloads (read 6 Dec 2026). The listing says card charges appear as \"AMDA\" rather than Ashley Madison unless the bank or card company changes it.","am_gplay",d="2026-12-06"),
 F("settlement","In December 2016 the owner of AshleyMadison.com settled with the FTC and 13 states plus the District of Columbia over the July 2015 hack that exposed member data. The investigation found lax security, misleading security claims, an incomplete \"Full Delete\" option and fake female \"engager profiles\" used to sell credits. The owner paid $1,657,000 immediately (the rest of a $17.5 million judgment was suspended) and agreed to a stronger data-security program and not to create fake profiles.","am_settlement",d="2026-12-06"),
)
for _f in PL("fansly")["facts"]:
    if _f["id"] in ("inactive","secure"): _f["checked"]=max(_f["checked"],"2026-12-01")

# Monthly refresh 2027-01-01: facts re-read against their official source today (see tools/verified_2027-01-01.json).
# Facts whose source could not be read today (OnlyFans help SPA, Ashley Madison help center 403, LiveJasmin FAQ/home, AFF/LoyalFans homepages) keep their previous check date.
setf("candy-ai","price","Premium shown in EUR on 1 Jan 2027 (viewed from Germany): 12 months at €3.99/month, 3 months at €8.99/month, or 1 month at €9.99 for the first month, then €13.99/month.")
setf("ashley-madison","iap","US App Store in-app purchases (top items listed on 1 Jan 2027): Introductory Package at $71.99 or $84.99; Premium Package at $104.99 or $120.99; Elite Package at $149.99, $186.99 or $197.99; Ultimate Package $249.99; 50 Credit Promo $14.99; Ashley Madison Preferred $32.99. Apple does not show how many credits each item contains.")
setf("ashley-madison","appstore","The US App Store lists the Ashley Madison app as free with in-app purchases, rated 18+, with 4.1 stars from 80K ratings (read 1 Jan 2027). The listing names Discreet Match, Stealth Mode for iOS, private photo masking, discreet billing, profile verification and report and block tools.")
setf("ashley-madison","gplay","Google Play lists the Ashley Madison app as free with in-app purchases, rated 18+ (USK), with 2.3 stars from 21.4K reviews and 1M+ downloads (read 1 Jan 2027). The listing says card charges appear as \"AMDA\" rather than Ashley Madison unless the bank or card company changes it.")
setf("fanvue","pay","Accepted: Visa and Mastercard (credit/debit, including Visa or Mastercard gift/prepaid cards), Apple Pay, Google Pay, PIX (Brazil), Wallet credits (top-up by card, Apple Pay or crypto) and PayPal for tips, paid posts, paid messages, media links and Wallet top-ups. Not accepted: Discover, Zelle, Cash App, bank transfers or direct debit, store gift cards.")
setf("fanvue","currency","Fans in the US, UK, eurozone or Brazil are charged in their local currency; the bank converts the payment and may add a currency-exchange fee.")
setf("stripchat","deactivate","Accounts can be deleted under Settings and Privacy > Delete Account; the account becomes inactive at once, can be reactivated until it is permanently deleted, and all data is deleted automatically after 18 months.")
_v4={tuple(k) for k in _V4["platforms"]}
for _p in P:
    for _f in _p["facts"]:
        if (_p["id"],_f["id"]) in _v4: _f["checked"]=D4
    _p["checked"]=max(_f["checked"] for _f in _p["facts"])

SH={'candy-ai': ('€9.99 first month, then €13.99/mo (EUR display)', '5 messages in total', '"EverAI"'), 'replika': ('$7.99–$14.99 monthly items (US App Store)', 'Free Use tier', 'Not documented'), 'nomi': ('$15.99/mo Standard (US App Store)', '50 messages per day', 'Not documented'), 'kindroid': ('$15.99/mo (US App Store); web usually cheaper', 'One-time preview, then read-only', 'Not documented'), 'onlyfans': ('Creator-set: $4.99–$50/mo, or free pages', 'Free creator pages exist', '"OnlyFans", "OF" or "OnlyFans.com"'), 'fansly': ('Creator-set, charged in USD', 'Free following', 'Not documented'), 'fanvue': ('Creator-set; local currency in the US, UK, eurozone and Brazil', 'Creator trials with 24h reminder', '"FANVUE" or "SHIFT HOLDINGS LTD"'), 'loyalfans': ('Creator-set; 30-day access per subscription', 'Free posts; card needed for trials', 'Not documented'), 'stripchat': ('Tokens; prices shown in your account, vary by country', 'Free to watch', 'Paymentico or another provider'), 'chaturbate': ('Supporter $19.95/mo; tokens bought separately', 'Not confirmed in official help', 'Not documented'), 'livejasmin': ('Credits; Premium from a 27.99-credit purchase', 'Free Chat area', '"JWSbill.com" or "CCbill.com"'), 'ashley-madison': ('Credit packages, $14.99–$249.99 (US App Store)', 'Daily Winks and Private Key requests', 'Discreet descriptor'), 'adultfriendfinder': ('Gold for 1, 3 or 12 months; price at checkout', 'Free sign-up', '"FFNHelp.com*FRIENDF"'), 'feeld': ('Majestic $29.99 per 30 days (US App Store)', 'Core features free', 'Not documented')}
for p in P: p["price_short"],p["free_short"],p["billing_short"]=SH[p["id"]]
def r05(x): return round(x*2)/2
rows=[]
for p in P:
    fids={f["id"] for f in p["facts"]}
    br={}; total=0; met_all=0; n_all=0
    for key,label,w,sigs in CRIT:
        met=sum(1 for s in sigs if p["signals"].get(s))
        for s in sigs:
            ev=p["signals"].get(s)
            if ev: assert all(e in fids for e in ev),(p["id"],s,ev)
            name=QSIG[p["category"]][s] if s.startswith("Q") else SIG[s]
            rows.append([p["id"],p["category"],key,s,name,1 if ev else 0,";".join(ev or []),"; ".join(next(f["source"] for f in p["facts"] if f["id"]==e) for e in (ev or []))])
        sc=r05(1+9*met/len(sigs)); br[key]=sc; total+=sc*w; met_all+=met; n_all+=len(sigs)
    p["breakdown"]=br; p["score"]=round(total/100,1); p["signals_met"]=met_all; p["signals_total"]=n_all
    for c in p["cons"]+p["pros"]:
        for e in c[1].split(","):
            if e: assert e in fids,(p["id"],e)
    p["pros"]=[{"text":t,"facts":[x for x in e.split(",") if x]} for t,e in p["pros"]]
    p["cons"]=[{"text":t,"facts":[x for x in e.split(",") if x]} for t,e in p["cons"]]
    p["facts_file"]=f"src/data/facts/{p['id']}.json"
    json.dump({"platform":p["id"],"name":p["name"],"checked":p["checked"],"facts":p["facts"]},open(f"{OUT}/src/data/facts/{p['id']}.json","w"),indent=2,ensure_ascii=False)
platforms=[{k:v for k,v in p.items() if k not in ("facts",)} for p in P]
for pl,p in zip(platforms,P): pl["fact_index"]={f["id"]:{"text":f["text"],"source":f["source"],"checked":f["checked"]} for f in p["facts"]}
json.dump({"checked":max(p["checked"] for p in P),"checked_full":D,"criteria":[{"key":k,"label":l,"weight":w,"signals":[{"id":s,"label":SIG.get(s)} for s in sg]} for k,l,w,sg in CRIT],"quality_signals":QSIG,"platforms":platforms},open(f"{OUT}/src/data/platforms.json","w"),indent=2,ensure_ascii=False)
with open(f"{OUT}/docs/scoring-inputs.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["platform","category","criterion","signal","signal_label","met","evidence_fact_ids","evidence_sources"]); w.writerows(rows)
with open(f"{OUT}/docs/facts.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["platform","fact_id","fact","source_url","source_type","checked"])
    for p in P:
        for x in p["facts"]: w.writerow([p["id"],x["id"],x["text"],x["source"],x["source_type"],x["checked"]])
aff={"_readme":"Single source of truth for outbound partner links. Every CTA renders as /go/<id>/ with rel=\"sponsored nofollow noopener\". While url is TODO, /go/<id>/ redirects to the platform's plain homepage (no tracking). Replace url with the affiliate link once the program is approved and set status to active.",
 "links":{p["id"]:{"name":p["name"],"go":f"https://hushpicks.com/go/{p['id']}/","url":"TODO","fallback":p["home"],"network":"TODO","status":"todo","subid_param":"TODO"} for p in P}}
_ap=f"{OUT}/src/data/affiliates.json"
if os.path.exists(_ap):  # keep real affiliate URLs already entered by hand
    _old=json.load(open(_ap)).get("links",{})
    for k,v in aff["links"].items():
        if k in _old: v.update({x:_old[k][x] for x in ("url","network","status","subid_param") if x in _old[k]})
json.dump(aff,open(_ap,"w"),indent=2,ensure_ascii=False); open(_ap,"a").write("\n")
for c in ["ai","fan","cam","dating"]:
    print(c,[(p["name"],p["score"],p["breakdown"],f'{p["signals_met"]}/{p["signals_total"]}') for p in sorted(P,key=lambda x:-x["score"]) if p["category"]==c])
print("facts:",sum(len(p["facts"]) for p in P))
