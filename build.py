"""Builds the static pages. Run: python3 build.py"""
from pathlib import Path

EMAIL = "wenzone.ai@gmail.com"
CONTACT_ZH = f'<p>請來信 <a href="mailto:{EMAIL}">{EMAIL}</a>。</p>'
CONTACT_EN = f'<p>Email us at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'
DATE_ZH, DATE_EN = "2026 年 12 月 21 日", "December 21, 2026"
ROOT = Path(__file__).parent
GOOGLE = "https://policies.google.com/privacy"
L = {
    "google": GOOGLE, "ads": "https://policies.google.com/technologies/ads",
    "firebase": "https://firebase.google.com/support/privacy",
    "rc": "https://www.revenuecat.com/privacy", "refund": "https://support.google.com/googleplay/answer/2479637",
    "subs": "https://play.google.com/store/account/subscriptions",
}

def a(key, text): return f'<a href="{L[key]}">{text}</a>'
def ul(*items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def sec(title, *parts): return f"<h3>{title}</h3>" + "".join(p if p.startswith("<") else f"<p>{p}</p>" for p in parts)

L["policy"] = "https://developers.google.com/terms/api-services-user-data-policy"
L["delete"] = "../delete-account/"
DELETE_URL = "https://wenzone-app.github.io/furvisor/delete-account/"

PRIVACY_ZH = "".join([
    "<p class=lead>「毛孩監工」（Furvisor，以下稱「本 App」）由獨立開發者 Wen（wenzone-app）開發。本 App 不需要註冊就能使用，毛孩資料預設只存在你的手機上。只有你自己選擇用 Google 帳戶登入並訂閱 Plus 時，資料才會同步到雲端。這份政策說明本 App 會處理哪些資料、為什麼、存在哪裡，以及你可以怎麼刪除。</p>",
    sec("存在你手機上的資料",
        "寵物的名字、照片、品種、心情與等級；專注紀錄、標籤、待辦、每日目標、成就；金幣、商店物品與房間佈置；App 設定。這些資料存在本 App 的私有空間，其他 App 讀不到。"),
    sec("Google 帳戶登入與跨裝置同步（選用）", ul(
        "<strong>登入：</strong>在設定頁按「用 Google 帳戶登入」時，我們透過 Google 與 Firebase Authentication 取得你的 Google 帳戶 email 與一組使用者 ID。我們只要求基本的身分資訊（openid、email、profile），不讀取你的聯絡人、雲端硬碟或其他 Google 資料。",
        "<strong>用途：</strong>只用來辨識你的帳戶、把 Plus 訂閱綁在帳戶上（RevenueCat 會收到這組使用者 ID），以及在你的裝置之間同步資料。不拿來做廣告、不賣給任何人、不轉給其他第三方。",
        "<strong>同步的資料：</strong>Plus 訂閱且已登入時，上面「存在你手機上的資料」（包含寵物照片）會上傳到 Google Firebase：Cloud Firestore（台灣 asia-east1 區域）與 Cloud Storage（美國區域）。只有你自己的帳戶能讀寫，傳輸過程加密。",
        "<strong>免費版登入：</strong>只建立帳戶（email、使用者 ID），不上傳寵物、紀錄或照片。",
        "<strong>退訂或到期：</strong>停止同步，雲端資料保留，重新訂閱時接著同步；你可以隨時刪除。",
        f"本 App 對 Google 使用者資料的使用遵守 {a('policy','Google API 服務使用者資料政策')}，包含「有限使用」的規定。")),
    sec("備份與匯出",
        "Android 自動備份會把本 App 的資料（含照片）存到你自己的 Google 帳戶，由系統設定控制。你也可以在 設定 › 資料備份 手動匯出成檔案，檔案存在你選的位置。"),
    sec("第三方服務會收到的資料", ul(
        "<strong>Firebase Analytics：</strong>App 使用事件（例如完成一輪專注、打開商店）與 App instance ID，用來了解功能使用情形。不包含寵物名字、照片、待辦內容。",
        "<strong>Firebase Crashlytics：</strong>當機紀錄、裝置型號、系統版本，用來修錯。",
        "<strong>Google AdMob：</strong>顯示獎勵廣告。會收到廣告 ID、IP 位址（推估大概位置）、與廣告的互動。歐洲等地區會先顯示同意訊息（UMP）。",
        "<strong>Google Play 帳款服務、RevenueCat：</strong>處理 Plus 訂閱，會收到購買紀錄與匿名 App 使用者 ID；登入後改用你的帳戶使用者 ID。",
        "<strong>Firebase Authentication、Cloud Firestore、Cloud Storage：</strong>見上方「Google 帳戶登入與跨裝置同步」。"),
        f"這些公司可能在台灣以外的地區（例如美國）處理資料。詳細內容請看 {a('google','Google 隱私權政策')}、{a('ads','Google 如何使用廣告資料')}、{a('firebase','Firebase 隱私權與安全性')}、{a('rc','RevenueCat 隱私權政策')}。我們不會出售你的個人資料。"),
    sec("App 使用的權限",
        "通知（專注與休息結束時提醒）、精準鬧鐘（準時結束，可在系統設定關閉）、網路（廣告、訂閱、統計、同步）、廣告 ID（廣告與統計）。選照片用 Android 相片挑選器，本 App 不會讀取你整個相簿。"),
    sec("保留與刪除", ul(
        f"<strong>刪除帳戶與雲端資料：</strong>App 內 設定 › 帳戶與同步 › 刪除帳戶。會刪除雲端的照片與資料，再刪除登入帳戶；手機上的資料保留。沒辦法開 App 時，請照{a('delete','刪除帳戶頁')}的說明寫信給我們，我們會在 30 天內刪除並回覆。",
        "<strong>手機上的資料：</strong>解除安裝本 App 或在系統設定清除資料就會刪除。自動備份與匯出檔請到 Google 帳戶與你存放的位置刪除。",
        "<strong>統計與當機資料：</strong>Firebase 依其設定保留（Analytics 最長 14 個月），不連結到你的姓名或 email。",
        "<strong>購買紀錄：</strong>依 Google Play 與稅務規定保留。")),
    sec("你的選擇",
        "可以在系統設定重設或停用廣告 ID、關閉通知與精準鬧鐘、關閉自動備份；不登入照樣能用全部核心功能；隨時登出或刪除帳戶。也可以寫信要求查詢或刪除我們持有的資料。"),
    sec("兒童", "本 App 不以 13 歲以下兒童為對象。如果你是家長，發現孩子提供了資料，請寫信給我們，我們會刪除。"),
    sec("政策更新", "政策有變動時會更新這一頁和生效日期；重大變動會在 App 內或商店頁說明。"),
    sec("聯絡我們", CONTACT_ZH),
])

PRIVACY_EN = "".join([
    "<p class=lead>Furvisor (\"the app\") is made by an independent developer, Wen (wenzone-app). You can use the app without an account, and your pet data stays on your phone by default. Your data is synced to the cloud only if you choose to sign in with Google and subscribe to Plus. This policy explains what data the app handles, why, where it is stored, and how to delete it.</p>",
    sec("Data stored on your phone",
        "Pet names, photos, breeds, mood and level; focus records, tags, to-dos, daily goals and achievements; coins, shop items and room decorations; app settings. This data is kept in the app's private storage, which other apps cannot read."),
    sec("Google sign-in and cross-device sync (optional)", ul(
        "<strong>Sign-in:</strong> When you tap \"Sign in with Google\" in Settings, we receive your Google account email address and a user ID through Google and Firebase Authentication. We request only basic identity scopes (openid, email, profile). We do not access your contacts, Drive or any other Google data.",
        "<strong>Use:</strong> Only to identify your account, link your Plus subscription to it (RevenueCat receives the user ID), and sync your data between your devices. We never use it for ads, sell it, or transfer it to other third parties.",
        "<strong>Synced data:</strong> When you are signed in with Plus, the data listed above (including pet photos) is uploaded to Google Firebase: Cloud Firestore (Taiwan, asia-east1) and Cloud Storage (United States). Only your own account can read or write it, and it is encrypted in transit.",
        "<strong>Free users who sign in:</strong> Only an account (email, user ID) is created. No pets, records or photos are uploaded.",
        "<strong>If Plus ends:</strong> Syncing stops and your cloud data is kept so you can pick up again if you resubscribe. You can delete it at any time.",
        f"Furvisor's use of information received from Google APIs adheres to the {a('policy','Google API Services User Data Policy')}, including the Limited Use requirements.")),
    sec("Backup and export",
        "Android Auto Backup saves the app's data (including photos) to your own Google account, controlled by your system settings. You can also export a file manually in Settings &gt; Data backup and store it wherever you choose."),
    sec("Data third-party services receive", ul(
        "<strong>Firebase Analytics:</strong> app usage events (for example finishing a focus round or opening the shop) and an app instance ID, to understand how features are used. No pet names, photos or to-do text.",
        "<strong>Firebase Crashlytics:</strong> crash logs, device model and OS version, to fix bugs.",
        "<strong>Google AdMob:</strong> shows rewarded ads. Receives the advertising ID, IP address (approximate location) and ad interactions. Users in the EEA and similar regions see a consent message (UMP) first.",
        "<strong>Google Play Billing and RevenueCat:</strong> process Plus subscriptions and receive purchase records and an anonymous app user ID, replaced by your account user ID after you sign in.",
        "<strong>Firebase Authentication, Cloud Firestore and Cloud Storage:</strong> see \"Google sign-in and cross-device sync\" above."),
        f"These companies may process data outside Taiwan, for example in the United States. See the {a('google','Google Privacy Policy')}, {a('ads','How Google uses advertising data')}, {a('firebase','Firebase privacy and security')} and the {a('rc','RevenueCat Privacy Policy')}. We do not sell your personal data."),
    sec("Permissions",
        "Notifications (when a focus round or break ends), exact alarms (to end on time; can be turned off in system settings), network (ads, subscriptions, analytics, sync), advertising ID (ads and analytics). Photos are picked with the Android photo picker; the app never reads your whole photo library."),
    sec("Retention and deletion", ul(
        f"<strong>Delete your account and cloud data:</strong> In the app, go to Settings &gt; Account &amp; sync &gt; Delete account. This deletes your cloud photos and data, then your sign-in account. Data on your phone stays. If you can't open the app, follow the {a('delete','Delete account page')} to email us, and we will delete your data and reply within 30 days.",
        "<strong>Data on your phone:</strong> Deleted when you uninstall the app or clear its data in system settings. Delete Auto Backup data and exported files from your Google account and wherever you saved them.",
        "<strong>Analytics and crash data:</strong> Kept according to Firebase settings (Analytics up to 14 months) and not linked to your name or email.",
        "<strong>Purchase records:</strong> Kept as required by Google Play and tax rules.")),
    sec("Your choices",
        "You can reset or disable the advertising ID, turn off notifications, exact alarms and Auto Backup in system settings; use all core features without signing in; and sign out or delete your account at any time. You can also email us to access or delete data we hold."),
    sec("Children", "The app is not directed at children under 13. If you are a parent and believe your child has given us data, email us and we will delete it."),
    sec("Changes", "We will update this page and its effective date when the policy changes, and explain major changes in the app or on the store listing."),
    sec("Contact", CONTACT_EN),
])

DELETE_ZH = "".join([
    "<p class=lead>本頁說明如何刪除「毛孩監工」（Furvisor，開發者 wenzone-app）的登入帳戶與雲端資料。</p>",
    sec("在 App 裡刪除（最快）",
        "<ol><li>打開毛孩監工，進入「設定」。</li><li>點最上面的帳戶卡，進入「帳戶與同步」。</li><li>點「刪除帳戶」，再按「刪除」確認（需要連上網路）。</li></ol>"),
    sec("沒辦法開 App 時",
        f"用登入的那個 Google 帳戶寄信到 <a href=\"mailto:{EMAIL}?subject=%E5%88%AA%E9%99%A4%E5%B8%B3%E6%88%B6\">{EMAIL}</a>，主旨寫「刪除帳戶」。我們確認是帳戶本人後，會在 30 天內刪除並回信通知。"),
    sec("會刪除的資料", ul(
        "登入帳戶（Google 帳戶 email、使用者 ID）",
        "雲端同步的寵物資料、照片、專注紀錄、待辦、成就、金幣與房間佈置")),
    sec("不會刪除的資料", ul(
        "<strong>手機上的資料：</strong>刪除帳戶後 App 照常使用。要一起刪除，請解除安裝 App 或在系統設定清除資料。",
        f"<strong>Plus 訂閱：</strong>刪除帳戶不會取消訂閱。請到 {a('subs','Google Play › 付款和訂閱')} 取消。",
        "<strong>購買紀錄：</strong>依 Google Play 與稅務規定保留。",
        "<strong>匿名統計與當機紀錄：</strong>不連結到你的帳戶，依 Firebase 設定最長保留 14 個月後自動刪除。")),
    "<p>更多資料處理方式請看<a href=\"../privacy/#zh\">隱私權政策</a>。</p>",
])

DELETE_EN = "".join([
    "<p class=lead>This page explains how to delete your Furvisor (毛孩監工, developer wenzone-app) sign-in account and cloud data.</p>",
    sec("Delete in the app (fastest)",
        "<ol><li>Open Furvisor and go to Settings.</li><li>Tap the account card at the top to open \"Account &amp; sync\".</li><li>Tap \"Delete account\", then \"Delete\" to confirm (an internet connection is required).</li></ol>"),
    sec("If you can't open the app",
        f"Email <a href=\"mailto:{EMAIL}?subject=Delete%20account\">{EMAIL}</a> from the Google account you signed in with, with the subject \"Delete account\". Once we confirm you own the account, we will delete your data within 30 days and reply to let you know."),
    sec("What is deleted", ul(
        "Your sign-in account (Google account email and user ID)",
        "Synced pets, photos, focus records, to-dos, achievements, coins and room decorations in the cloud")),
    sec("What is kept", ul(
        "<strong>Data on your phone:</strong> The app keeps working after you delete your account. To remove it too, uninstall the app or clear its data in system settings.",
        f"<strong>Your Plus subscription:</strong> Deleting your account does not cancel it. Cancel in {a('subs','Google Play &gt; Payments &amp; subscriptions')}.",
        "<strong>Purchase records:</strong> Kept as required by Google Play and tax rules.",
        "<strong>Anonymous analytics and crash logs:</strong> Not linked to your account; deleted automatically after up to 14 months under Firebase settings.")),
    "<p>See the <a href=\"../privacy/#en\">Privacy Policy</a> for more on how data is handled.</p>",
])

TERMS_ZH = "".join([
    "<p class=lead>使用毛孩監工，就表示你同意這份條款。如果不同意，請不要使用 App。</p>",
    sec("使用 App", "你可以為個人、非商業用途使用毛孩監工。請不要破解、干擾 App 或用它做違法的事。未成年人請先取得法定代理人同意再訂閱。"),
    sec("你的照片與內容", "你加入的照片、名字和文字仍然屬於你，並存在你的手機上；登入並訂閱 Plus 時也會同步到你的雲端帳戶。請只使用你有權使用的照片。資料處理方式請看<a href=\"../privacy/#zh\">隱私權政策</a>。"),
    sec("Plus 訂閱", ul(
        "Plus 有月方案 NT$59 與年方案 NT$590。實際價格、稅金與試用資格以 Google Play 結帳畫面為準。",
        "訂閱會自動續訂，並由你的 Google Play 帳號付款，直到你取消為止。",
        f"想停止續訂，請在目前期間結束的至少 24 小時前，到 {a('subs','Google Play 訂閱')}取消。取消後，Plus 可以用到該期結束。只解除安裝 App 不會取消訂閱。",
        "有免費試用時，試用結束前沒有取消，就會開始收費。",
        f"退款依 {a('refund','Google Play 退款政策')}與適用法律辦理。",
        "價格調整會依 Google Play 的規定事先通知你。")),
    sec("金幣與虛擬物品", "金幣、造型和裝飾只能在 App 內使用，沒有現金價值，不能兌換現金、轉讓或退款。"),
    sec("廣告獎勵", "看完獎勵廣告才能得到獎勵，每天有次數上限。廣告不一定隨時都有。"),
    sec("服務變動與責任", "我們會盡力讓 App 正常運作，但以「現況」提供，不保證永遠不中斷或沒有錯誤。資料存在你的手機上，建議開啟備份或定期匯出。在法律允許的範圍內，我們不對間接損失或資料遺失負責。本條款不影響你依消費者保護法等法律享有的權利。"),
    sec("條款更新", "內容有變動時，我們會更新本頁與上方的日期。重大變動會在 App 或商店頁面說明。"),
    sec("準據法", "本條款以中華民國（台灣）法律為準據法。如果你居住地的法律提供強制性的消費者保護，仍然適用。"),
    sec("聯絡我們", CONTACT_ZH),
])

TERMS_EN = "".join([
    "<p class=lead>By using Furvisor you agree to these terms. If you do not agree, please do not use the app.</p>",
    sec("Using the app", "You may use Furvisor for personal, non-commercial purposes. Do not tamper with or disrupt the app, or use it for anything illegal. If you are a minor, get your legal guardian's consent before subscribing."),
    sec("Your photos and content", "The photos, names and text you add remain yours. They are stored on your phone and, if you sign in with Plus, synced to your cloud account. Only use photos you have the right to use. See the <a href=\"../privacy/#en\">Privacy Policy</a> for how data is handled."),
    sec("Plus subscription", ul(
        "Plus costs NT$59 per month or NT$590 per year. The Google Play checkout screen shows the actual price, taxes and trial eligibility.",
        "Subscriptions renew automatically and are charged to your Google Play account until you cancel.",
        f"To stop renewal, cancel in {a('subs','Google Play subscriptions')} at least 24 hours before the current period ends. Plus stays active until the end of that period. Uninstalling the app does not cancel the subscription.",
        "If a free trial is offered, you are charged when it ends unless you cancel first.",
        f"Refunds follow the {a('refund','Google Play refund policy')} and applicable law.",
        "You will be told about price changes in advance, as Google Play requires.")),
    sec("Coins and virtual items", "Coins, outfits and decorations can only be used in the app. They have no cash value and cannot be exchanged for cash, transferred or refunded."),
    sec("Ad rewards", "You receive a reward only after finishing a rewarded ad, up to a daily limit. Ads are not always available."),
    sec("Availability and liability", "We do our best to keep the app working, but it is provided \"as is\", without a promise that it will be uninterrupted or error-free. Your data is stored on your phone, so we recommend turning on backup or exporting regularly. To the extent the law allows, we are not liable for indirect loss or loss of data. Nothing in these terms limits your rights under consumer protection law."),
    sec("Changes", "When these terms change, we update this page and the date above. We explain major changes in the app or on the store page."),
    sec("Governing law", "These terms are governed by the laws of Taiwan (Republic of China). Mandatory consumer protections where you live still apply."),
    sec("Contact", CONTACT_EN),
])

def page(title, up, body, desc):
    return f"""<!DOCTYPE html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<main>
{body}
</main>
</body>
</html>
"""

def bilingual(zh_title, en_title, zh, en):
    return f"""<nav><a href="../../">毛孩監工 Furvisor</a><span><a href="#zh">中文</a><a href="#en">English</a></span></nav>
<article id="zh"><h1>{zh_title}</h1><p class="date">生效日期：{DATE_ZH}</p>{zh}</article>
<hr>
<article id="en" lang="en"><h2 class="title">{en_title}</h2><p class="date">Effective {DATE_EN}</p>{en}</article>"""

def write(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")

write("furvisor/privacy/index.html", page("隱私權政策 Privacy Policy｜毛孩監工 Furvisor", "../../", bilingual("隱私權政策", "Privacy Policy", PRIVACY_ZH, PRIVACY_EN), "毛孩監工 Furvisor 隱私權政策"))
write("furvisor/delete-account/index.html", page("刪除帳戶 Delete Account｜毛孩監工 Furvisor", "../../", bilingual("刪除毛孩監工帳戶", "Delete your Furvisor account", DELETE_ZH, DELETE_EN), "刪除毛孩監工 Furvisor 帳戶與雲端資料"))
write("furvisor/terms/index.html", page("使用條款 Terms of Use｜毛孩監工 Furvisor", "../../", bilingual("使用條款", "Terms of Use", TERMS_ZH, TERMS_EN), "毛孩監工 Furvisor 使用條款"))
write("index.html", page("毛孩監工 Furvisor", "", """<h1>毛孩監工 Furvisor</h1>
<p class="lead">讓自己的貓狗陪你專注的番茄鐘。<br><span lang="en">A focus timer supervised by your own cat or dog.</span></p>
<p>上傳自家毛孩的照片，讓牠當你的專注夥伴。每專注一輪，毛孩就會長大、心情變好，還能賺金幣佈置牠的房間；中途離開牠會難過。訂閱 Plus 可以免看廣告、養更多毛孩，並用 Google 帳戶跨裝置同步。</p>
<p lang="en">Add a photo of your own cat or dog and let them keep you on task. Every focus round helps your pet grow, lifts their mood and earns coins to decorate their room; leave early and they get sad. Plus removes ads, lets you keep more pets and syncs across devices with your Google account.</p>
<ul class="links"><li><a href="furvisor/privacy/">隱私權政策 Privacy Policy</a></li><li><a href="furvisor/terms/">使用條款 Terms of Use</a></li><li><a href="furvisor/delete-account/">刪除帳戶 Delete Account</a></li></ul>""", "毛孩監工 Furvisor"))
