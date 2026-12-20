"""Builds the static pages. Run: python3 build.py"""
from pathlib import Path

ISSUES = "https://github.com/wenzone-app/wenzone-app.github.io/issues"
CONTACT_ZH = f'<p>請到 <a href="{ISSUES}">GitHub 問題頁</a>留言。這裡的內容是公開的，請不要寫出個人資料。</p>'
CONTACT_EN = f'<p>Open an issue on our <a href="{ISSUES}">GitHub issues page</a>. It is public, so please do not include personal data.</p>'
DATE_ZH, DATE_EN = "2026 年 12 月 20 日", "December 20, 2026"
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

PRIVACY_ZH = "".join([
    "<p class=lead>毛孩監工不需要註冊帳號。你的毛孩資料和照片存在你自己的手機上，我們沒有伺服器收集這些內容。App 使用 Google 和 RevenueCat 的服務來處理統計、當機回報、廣告與訂閱，以下說明它們會收到什麼。</p>",
    sec("存在你手機上的資料", ul(
        "毛孩的名字、種類、品種、照片、等級與心情",
        "專注紀錄、每日目標、成就、待辦事項與自訂標籤",
        "金幣、商店物品、造型、房間佈置與 App 設定"),
        "照片由你自己選擇或拍攝，App 只會讀取你選的那一張，縮小後存在 App 的私人空間。照片、毛孩名字和待辦內容都不會傳給我們，也不會放進統計資料。"),
    sec("備份與匯出", ul(
        "<strong>Android 自動備份：</strong>如果你的手機開啟了備份，Android 會把上述資料（包含照片）備份到你自己的 Google 帳號，換手機時可以還原。你可以在手機的系統設定關閉。",
        "<strong>手動匯出：</strong>你可以把資料匯出成檔案，存放或分享到哪裡由你決定。檔案包含照片，請妥善保管。")),
    sec("第三方服務會收到的資料",
        f"<h4>使用統計：Google Firebase Analytics</h4><p>記錄功能的使用情況，例如開始或完成一輪專注、專注幾分鐘、得到多少金幣、毛孩的種類與品種、看過付費畫面。只包含數字與代號，不含毛孩名字、照片或待辦內容。Firebase 也會自動收集裝置型號、系統版本、語言、大略地區、App 識別碼，以及可用時的廣告 ID。</p>",
        f"<h4>當機回報：Google Firebase Crashlytics</h4><p>App 當掉時，傳送錯誤內容、裝置型號、系統版本與安裝識別碼，用來修正問題。</p>",
        f"<h4>獎勵廣告：Google AdMob</h4><p>只有在你主動選擇看廣告換金幣時才會播放。AdMob 會使用廣告 ID、IP 位址、裝置資訊與廣告互動紀錄，用來提供廣告、衡量成效與防止濫用。在歐洲經濟區、英國等需要同意的地區，會先詢問你的選擇。Plus 使用者不會載入或看到廣告，但廣告元件仍會在 App 啟動時初始化。</p>",
        f"<h4>訂閱：Google Play 與 RevenueCat</h4><p>付款由 Google Play 處理，我們看不到你的信用卡資料。RevenueCat 會收到隨機產生的匿名識別碼、購買紀錄與訂閱狀態，用來確認 Plus 是否有效。</p>",
        f"<p>這些公司可能在台灣以外的地區（例如美國）處理資料。詳細內容請看 {a('google','Google 隱私權政策')}、{a('ads','Google 如何使用廣告資料')}、{a('firebase','Firebase 隱私權與安全性')}、{a('rc','RevenueCat 隱私權政策')}。我們不會出售你的個人資料。</p>"),
    sec("App 使用的權限", ul(
        "<strong>通知：</strong>只在專注與休息結束時提醒你。",
        "<strong>鬧鐘與提醒：</strong>讓結束通知準時出現，可以不開啟。",
        "<strong>網路：</strong>用於廣告、訂閱、統計與當機回報。",
        "<strong>廣告 ID：</strong>用於上述廣告與統計服務。")),
    sec("保留與刪除", ul(
        "解除安裝 App，或在系統設定清除 App 資料，就會刪除手機上的資料。",
        "自動備份可以在你的 Google 帳號或手機的備份設定中刪除。你匯出的檔案要自行刪除。",
        "統計與當機資料依 Firebase 的保留設定，到期後自動刪除。",
        "購買紀錄由 Google Play 與 RevenueCat 依法令與各自的政策保留。")),
    sec("你的選擇", ul(
        "在 Android 設定中刪除或重設廣告 ID。",
        "關閉通知、鬧鐘權限或自動備份。",
        "與我們聯絡，詢問、查閱、更正或要求刪除與你有關的資料。因為我們沒有帳號系統，可能需要你提供協助識別的資訊，有些匿名資料也可能無法對應到你。")),
    sec("兒童", "毛孩監工不是專為 13 歲以下兒童設計，我們也不會刻意收集兒童的個人資料。如果你認為孩子提供了個人資料，請與我們聯絡。"),
    sec("政策更新", "內容有變動時，我們會更新本頁與上方的日期。重大變動會在 App 或商店頁面說明。"),
    sec("聯絡我們", CONTACT_ZH),
])

PRIVACY_EN = "".join([
    "<p class=lead>Furvisor needs no account. Your pets and photos stay on your phone, and we run no server that collects them. The app uses Google and RevenueCat services for statistics, crash reports, ads and subscriptions. This page explains what they receive.</p>",
    sec("Data stored on your phone", ul(
        "Your pets' names, species, breeds, photos, levels and moods",
        "Focus sessions, daily goals, achievements, to-dos and custom tags",
        "Coins, shop items, outfits, room decorations and app settings"),
        "You pick or take each photo yourself. The app reads only the photo you choose, makes it smaller and keeps it in its private storage. Photos, pet names and to-do text are never sent to us or included in statistics."),
    sec("Backup and export", ul(
        "<strong>Android Auto Backup:</strong> if backup is on, Android saves the data above, including photos, to your own Google account so it can be restored on a new phone. You can turn this off in system settings.",
        "<strong>Manual export:</strong> you can export your data to a file and choose where it goes. The file includes photos, so keep it safe.")),
    sec("Data third-party services receive",
        "<h4>Usage statistics: Google Firebase Analytics</h4><p>Records how features are used, such as starting or finishing a focus round, its length, coins earned, pet species and breed, and views of the subscription screen. Events contain only numbers and codes, never pet names, photos or to-do text. Firebase also automatically collects device model, system version, language, approximate region, an app identifier and, where available, the advertising ID.</p>",
        "<h4>Crash reports: Google Firebase Crashlytics</h4><p>If the app crashes, it sends the error details, device model, system version and an installation identifier so we can fix the problem.</p>",
        "<h4>Rewarded ads: Google AdMob</h4><p>Ads play only when you choose to watch one for coins. AdMob uses the advertising ID, IP address, device information and ad interactions to serve ads, measure them and prevent abuse. Where consent is required, such as the European Economic Area and the UK, you are asked first. Plus members never load or see ads, but the ads component still initializes when the app starts.</p>",
        "<h4>Subscriptions: Google Play and RevenueCat</h4><p>Google Play handles payment, and we never see your card details. RevenueCat receives a random anonymous identifier, purchase history and subscription status to confirm whether Plus is active.</p>",
        f"<p>These companies may process data outside Taiwan, for example in the United States. See the {a('google','Google Privacy Policy')}, {a('ads','How Google uses advertising data')}, {a('firebase','Firebase privacy and security')} and the {a('rc','RevenueCat Privacy Policy')}. We do not sell your personal data.</p>"),
    sec("Permissions", ul(
        "<strong>Notifications:</strong> only to tell you when focus or a break ends.",
        "<strong>Alarms and reminders:</strong> so those notifications arrive on time. Optional.",
        "<strong>Network:</strong> for ads, subscriptions, statistics and crash reports.",
        "<strong>Advertising ID:</strong> for the ad and statistics services above.")),
    sec("Retention and deletion", ul(
        "Uninstalling the app, or clearing its data in system settings, deletes the data on your phone.",
        "You can delete automatic backups in your Google account or your phone's backup settings. Delete exported files yourself.",
        "Statistics and crash data are deleted automatically according to Firebase's retention settings.",
        "Google Play and RevenueCat keep purchase records as required by law and their own policies.")),
    sec("Your choices", ul(
        "Delete or reset your advertising ID in Android settings.",
        "Turn off notifications, the alarm permission or automatic backup.",
        "Contact us to ask about, access, correct or delete data related to you. We have no accounts, so we may need details to help identify it, and some anonymous data may be impossible to link to you.")),
    sec("Children", "Furvisor is not directed at children under 13, and we do not knowingly collect their personal data. If you believe a child has provided personal data, please contact us."),
    sec("Changes", "When this policy changes, we update this page and the date above. We explain major changes in the app or on the store page."),
    sec("Contact", CONTACT_EN),
])

TERMS_ZH = "".join([
    "<p class=lead>使用毛孩監工，就表示你同意這份條款。如果不同意，請不要使用 App。</p>",
    sec("使用 App", "你可以為個人、非商業用途使用毛孩監工。請不要破解、干擾 App 或用它做違法的事。未成年人請先取得法定代理人同意再訂閱。"),
    sec("你的照片與內容", "你加入的照片、名字和文字仍然屬於你，並存在你的手機上。請只使用你有權使用的照片。資料處理方式請看<a href=\"../privacy/#zh\">隱私權政策</a>。"),
    sec("Plus 訂閱", ul(
        "Plus 有月方案 NT$90 與年方案 NT$690。實際價格、稅金與試用資格以 Google Play 結帳畫面為準。",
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
    sec("Your photos and content", "The photos, names and text you add remain yours and are stored on your phone. Only use photos you have the right to use. See the <a href=\"../privacy/#en\">Privacy Policy</a> for how data is handled."),
    sec("Plus subscription", ul(
        "Plus costs NT$90 per month or NT$690 per year. The Google Play checkout screen shows the actual price, taxes and trial eligibility.",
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
write("furvisor/terms/index.html", page("使用條款 Terms of Use｜毛孩監工 Furvisor", "../../", bilingual("使用條款", "Terms of Use", TERMS_ZH, TERMS_EN), "毛孩監工 Furvisor 使用條款"))
write("index.html", page("毛孩監工 Furvisor", "", """<h1>毛孩監工 Furvisor</h1>
<p class="lead">讓自己的貓狗陪你專注的番茄鐘。<br><span lang="en">A focus timer supervised by your own cat or dog.</span></p>
<ul class="links"><li><a href="furvisor/privacy/">隱私權政策 Privacy Policy</a></li><li><a href="furvisor/terms/">使用條款 Terms of Use</a></li></ul>""", "毛孩監工 Furvisor"))
