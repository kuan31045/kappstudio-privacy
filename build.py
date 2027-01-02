"""從雙語政策文字產生靜態網頁，所有站內連結皆使用相對路徑。"""
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / 'docs'
MAIL = 'kuanappstudio@gmail.com'
CLOUDFLARE_POLICY = 'https://www.cloudflare.com/privacypolicy/'
CATALOG_VERSIONS = {
    'imagecompressor': '1.3.0',
    'imageresizer': '1.2.0',
    'imageconverter': '1.2.0',
    'photoprivacy': '1.1.0',
    'phototopdf': '1.4.0',
    'pdfcompressor': '1.2.0',
    'permutationcombination': '4.2.0',
    'weightedaveragegrades': '3.1.0',
    'unitconverter': '1.1.0',
    'tallylist': '1.3.0',
    'wordcount': '2.1.0',
    'tickfinch': '1.6.0',
}
REBUILT_VERSIONS = {
    'rgbtool': '2.1.0',
    'weightedaveragegrades': CATALOG_VERSIONS['weightedaveragegrades'],
    'permutationcombination': CATALOG_VERSIONS['permutationcombination'],
    'wordcount': CATALOG_VERSIONS['wordcount'],
    'dice': '2.0.1',
}
# 依序為 Android 套件名稱及 iOS 識別碼，保留既有 Google Play 套件名稱。
REBUILT_IDS = {
    'rgbtool': ('kevin.kuan.rgbmaker', 'kevin.kuan.rgbmaker'),
    'weightedaveragegrades': ('appinventor.ai_1032041.grades', 'com.kappstudio.weightedaveragegrades'),
    'permutationcombination': ('appinventor.ai_1032041.math', 'com.kappstudio.permutationcombination'),
    'wordcount': ('akuang4ni.wordcount', 'akuang4ni.wordcount'),
    'dice': ('com.kappstudio.dice', 'com.kappstudio.dice'),
}
POLICY_DATES = {
    'quickqr': '2026-12-30',
    'tempointerval': '2026-12-30',
    'tallylist': '2027-01-02',
    'pocketlevel': '2026-12-30',
    'phototopdf': '2027-01-02',
    'tickfinch': '2027-01-02',
    'imagecompressor': '2027-01-02',
    'pdfcompressor': '2027-01-02',
    'imageresizer': '2027-01-02',
    'unitconverter': '2027-01-02',
    'imageconverter': '2027-01-02',
    'photoprivacy': '2027-01-02',
    'trainschedule': '2027-01-01',
    'rgbtool': '2027-01-02',
    'weightedaveragegrades': '2027-01-02',
    'permutationcombination': '2027-01-02',
    'wordcount': '2027-01-02',
    'dice': '2027-01-02',
}
APPS = {
    'quickqr': ('輸入內容與分享圖片', 'Text and shared QR images'),
    'tempointerval': ('計時設定與提示音', 'Timer presets and sound cues'),
    'tallylist': ('計數清單與系統備份', 'Counters and system backups'),
    'pocketlevel': ('感測器、快速設定與控制中心', 'Sensors, Quick Settings and Control Center'),
    'phototopdf': ('相簿、文件掃描與檔案分享', 'Images, document scans and file sharing'),
    'tickfinch': ('點拍測速、節拍設定與背景播放', 'Tap tempo, metronome settings and background playback'),
    'imagecompressor': ('選取圖片與本機壓縮', 'Image selection and on-device compression'),
    'pdfcompressor': ('文件選取、影像化與匯出', 'PDF selection, page rendering and export'),
    'imageresizer': ('選取圖片與調整尺寸', 'Image selection and resizing'),
    'unitconverter': ('離線計算與數字輸入', 'Offline calculations and number entry'),
    'imageconverter': ('選取圖片與格式轉換', 'Image selection and conversion'),
    'photoprivacy': ('位置資訊與圖片中繼資料', 'Location and image metadata'),
    'trainschedule': ('班次查詢、營運公告與最愛路線', 'Timetables, service alerts and favorite routes'),
    'rgbtool': ('圖片取色、收藏與色碼複製', 'Picking, saving and copying colors'),
    'weightedaveragegrades': ('成績單、學分與本機儲存', 'Grade sheets, credits and local storage'),
    'permutationcombination': ('離線運算與完整數字複製', 'Offline calculations and copying results'),
    'wordcount': ('中文字數、剪貼簿與本機儲存', 'Chinese character counts, clipboard and local storage'),
    'dice': ('擲骰結果與本機音效', 'Dice rolls and sound effects'),
}
# 只列出已核對公開商店頁、開發者及套件名稱的下載連結。
PLAY_URLS = {
    'quickqr': 'https://play.google.com/store/apps/details?id=com.kappstudio.quickqr',
    'tallylist': 'https://play.google.com/store/apps/details?id=com.kappstudio.tallylist',
    'pocketlevel': 'https://play.google.com/store/apps/details?id=com.kappstudio.pocketlevel',
    'tempointerval': 'https://play.google.com/store/apps/details?id=com.kappstudio.tempointerval',
    'phototopdf': 'https://play.google.com/store/apps/details?id=com.kappstudio.phototopdf',
    'tickfinch': 'https://play.google.com/store/apps/details?id=com.kappstudio.tickfinch',
    'imagecompressor': 'https://play.google.com/store/apps/details?id=com.kappstudio.imagecompressor',
    'pdfcompressor': 'https://play.google.com/store/apps/details?id=com.kappstudio.pdfcompressor',
    'imageresizer': 'https://play.google.com/store/apps/details?id=com.kappstudio.imageresizer',
    'unitconverter': 'https://play.google.com/store/apps/details?id=com.kappstudio.unitconverter',
    'imageconverter': 'https://play.google.com/store/apps/details?id=com.kappstudio.imageconverter',
    'photoprivacy': 'https://play.google.com/store/apps/details?id=com.kappstudio.photoprivacy',
    'trainschedule': 'https://play.google.com/store/apps/details?id=com.kappstudio.trainschedule',
    'rgbtool': 'https://play.google.com/store/apps/details?id=kevin.kuan.rgbmaker',
    'weightedaveragegrades': 'https://play.google.com/store/apps/details?id=appinventor.ai_1032041.grades',
    'permutationcombination': 'https://play.google.com/store/apps/details?id=appinventor.ai_1032041.math',
    'wordcount': 'https://play.google.com/store/apps/details?id=akuang4ni.wordcount',
    'dice': 'https://play.google.com/store/apps/details?id=com.kappstudio.dice',
}
FILES = {'zh-Hant': 'zh-Hant.html', 'en': 'index.html'}
LANGS = {'zh-Hant': '繁體中文', 'en': 'English'}
PLATFORMS = {'zh-Hant': 'Android 與 iOS', 'en': 'Android and iOS'}
HOST_POLICY = 'https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement'
ARROW = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12h15m-6-6 6 6-6 6"/></svg>'
MARK = '<svg width="32" height="32" viewBox="0 0 36 36" aria-hidden="true"><rect width="36" height="36" rx="10" fill="#2448cf"/><path fill="#fff" d="M9 8h5v20H9zm6 11L23 8h6l-8 10 8 10h-6z"/></svg>'


def inline(text):
    # 僅支援政策使用的 HTTPS 文字連結。
    return re.sub(r'\[([^\]]+)\]\((https://[^\s)]+)\)', r'<a href="\2">\1</a>', escape(text))


def catalog_details(slug, zh):
    if zh:
        label = 'More Apps' if slug == 'tickfinch' else '更多 App'
        return [
            f'即使選單裡沒有推薦項目，App 仍可能讀取清單。只有在你點選「{label}」後，App 才會讀取圖示，並下載快取中缺少或已更新的圖示。App 在裝置上依群組與平台篩選，排除自己和未上架的 iOS 項目。沒有合適項目時，選單會隱藏這個入口。',
            f'App 透過 HTTPS 向 Cloudflare Pages 取得公開清單（JSON）與圖示。Android 版使用網路權限（INTERNET）。Cloudflare 會收到 IP 位址和請求的檔案路徑等連線資訊，用於提供及保護服務。資料處理和保留方式見 [Cloudflare 隱私權政策]({CLOUDFLARE_POLICY})。此功能不會查詢已安裝的 App 清單，也沒有整合行為分析或追蹤工具。',
            'App 會將有效清單和圖示存在裝置的私人快取，供下次載入時使用。更新失敗時可沿用上次的有效清單。沒有有效清單時，入口會隱藏。快取沒有固定保存期限，不納入系統自動備份，系統可隨時清除。你可以在 Android 清除 App 快取，或在 iOS 選擇「刪除 App」移除本機快取。',
            '只有在你點選推薦項目後，App 才會請系統開啟該項目。Android 會用套件名稱嘗試開啟對應 App，找不到時改開 Google Play 商店頁或交由瀏覽器開啟。iOS 可透過支援的通用連結開啟對應 App，否則開啟 App Store 商店頁。連結只指定目標 App，不附帶你的內容。商店、瀏覽器或開啟的 App 會依各自的政策處理後續操作。',
        ]
    return [
        'The app may request the list even if the menu has no recommendations. Only after you tap More Apps does it load icons and download any missing or updated ones. It filters the list on your device by group and platform, excluding itself and unpublished iOS listings. The menu hides More Apps when there is nothing to show.',
        f'The app uses HTTPS to fetch the public list (JSON) and icons from Cloudflare Pages. Android uses the INTERNET permission. Cloudflare receives connection details such as your IP address and requested file path to deliver and protect the service. See the [Cloudflare Privacy Policy]({CLOUDFLARE_POLICY}) for processing and retention details. This feature does not request a list of installed apps or include usage analytics or tracking tools.',
        'The app caches the list and icons in private storage on your device. If an update fails, it can use the last valid list. Without a valid list, the menu hides More Apps. The cache has no fixed expiry date. The system excludes it from automatic backups and may clear it at any time. You can clear the app cache on Android or choose Delete App on iOS to remove the local cache.',
        'Only when you tap a listing does the app ask the system to open it. Android uses the package name to open the selected app. If it is missing, Android opens its Google Play page in the store or a browser. On iOS, the system can open the app with a supported universal link. Otherwise it opens the App Store page. The link identifies the selected app and includes none of your content. The store, browser or selected app handles subsequent activity under its own policy.',
    ]


def theme_details(slug, zh):
    version = CATALOG_VERSIONS[slug]
    system_backup = slug in ('phototopdf', 'tallylist')
    if zh:
        return '深色主題與備份', [
            f'從 {version} 版起，App 預設跟隨系統外觀。手動切換深色主題後，App 會在裝置上保存你的選擇，直到你再次變更或移除本機資料。',
            ('依你的設定，Android 可能備份、還原或移轉這項偏好。' if system_backup else
             'Android 版已停用系統自動雲端備份，部分裝置仍可能在換機時移轉這項偏好。') +
            '清除 App 儲存空間或解除安裝可移除本機設定。iOS 可能依你的設定備份及還原偏好。選擇「刪除 App」可移除本機設定，「卸載 App」會保留設定。已有的系統備份需另行管理。',
        ]
    return 'Dark theme and backups', [
        f'From version {version}, the app initially follows the system appearance. If you switch the dark theme on or off, the app saves your choice on your device until you change it or remove local data.',
        ('Android may back up, restore or transfer this preference depending on your settings. ' if system_backup else
         'The app disables automatic cloud backups on Android. Some devices may still transfer this preference to a new device. ') +
        'Clear the app’s storage or uninstall it to remove the local setting. On iOS, system backups may include and restore this preference depending on your settings. Delete App removes the local setting. Offload App keeps it. Manage existing system backups separately.',
    ]


def load(slug, lang):
    parts = (ROOT / 'policies' / f'{slug}.{lang}.md').read_text(encoding='utf-8').strip().split('\n\n')
    assert parts[0].startswith('# ') and parts[2].startswith('## ')
    name, summary = parts[0][2:], parts[1]
    policy_name = f'{name} 1.0.9' if slug == 'trainschedule' else name
    sections = []
    for item in parts[2:]:
        if item.startswith('## '):
            sections.append((item[3:], []))
        else:
            sections[-1][1].append(item)
    if slug in CATALOG_VERSIONS:
        # 只補充線上目錄的段落，舊版內建清單的處理方式不同。
        caption, paragraphs = sections[-1]
        assert CATALOG_VERSIONS[slug] in caption and ('更多 App' in caption or 'More Apps' in caption)
        paragraphs.extend(catalog_details(slug, lang == 'zh-Hant'))
        if slug not in REBUILT_IDS and slug != 'tickfinch':
            sections.append(theme_details(slug, lang == 'zh-Hant'))
    if slug in REBUILT_IDS:
        if slug not in CATALOG_VERSIONS:
            policy_name = f'{name} {REBUILT_VERSIONS[slug]}'
        if lang == 'zh-Hant':
            caption = '系統備份' if slug == 'dice' else '顯示偏好與系統備份'
            preference = '首次使用時，畫面跟隨系統的深淺色設定。手動切換後，App 會在裝置上記住你的選擇，直到你再次變更或移除本機資料。'
            backups = [
                'Android 版已停用系統自動雲端備份，部分裝置仍可能在換機時直接移轉 App 資料。若要移除全部本機資料，可在系統設定中清除這款 App 的儲存空間或解除安裝。',
                'iOS 可能依你的設定備份和還原 App 資料。「刪除 App」會移除本機資料，「卸載 App」會保留資料。既有系統備份需另行管理。']
        else:
            caption = 'System backups' if slug == 'dice' else 'Appearance and system backups'
            preference = 'The app initially follows your device’s light or dark appearance. If you switch modes in the app, it stores your preference on the device until you change it again or remove the local data.'
            backups = [
                'On Android, the app disables automatic cloud backup. Some devices may still transfer app data directly to another device. To remove all local data, clear the app’s storage in system settings or uninstall it.',
                'On iOS, system backups may include and restore app data depending on your settings. Delete App removes local data. Offload App keeps it. Manage existing backups separately.']
        sections.append((caption, backups if slug == 'dice' else [preference, *backups]))
    if lang == 'zh-Hant':
        sections += [
            ('資料保護', [
                f'本政策適用於 Kapp Studio 的「{policy_name}」Android 與 iOS 版本。你不需要註冊帳戶，App 也不顯示廣告。Kapp Studio 不會販售你的資料。兩個平台都透過系統的應用程式隔離機制，限制其他 App 直接存取本 App 的私人資料。',
                f'當你瀏覽這份政策時，網站代管服務 GitHub Pages 會基於安全目的記錄訪客的 IP 位址。詳情請見 [GitHub 隱私權聲明]({HOST_POLICY})。']),
            ('聯絡開發者', [
                '如有隱私權問題，或希望查詢、更正或刪除資料，請來信 Kapp Studio 並註明 App 名稱。無須附上私人檔案或敏感內容。',
                '來信時，我們會收到你的電子郵件地址和你提供的內容，用於處理你的請求。郵件與手機上的 App 資料分開保存，解除安裝不會刪除往來郵件。你也可以來信要求刪除往來紀錄。'])
        ]
    else:
        sections += [
            ('Data protection', [
                f'This policy covers {policy_name} by Kapp Studio on Android and iOS. The app requires no account and shows no ads. Kapp Studio does not sell your data. Both operating systems use app sandboxing to restrict other apps’ direct access to this app’s private data.',
                f'When you visit this policy page, our hosting provider, GitHub Pages, logs your IP address for security purposes. See the [GitHub Privacy Statement]({HOST_POLICY}) for details.']),
            ('Contact the developer', [
                'For privacy questions or requests to access, correct or delete data, email Kapp Studio and include the app name. You do not need to attach private files or sensitive content.',
                'When you email us, we receive your email address and the content you send to handle your request. Emails are stored separately from the app’s local data. Uninstalling the app does not delete correspondence. You can also email us to request its deletion.'])
        ]
    return name, summary, sections


def icon(slug, prefix=''):
    return f'<img src="{prefix}assets/{slug}.png" width="54" height="54" alt="">'


def page(lang, title, content, home=False):
    zh = lang == 'zh-Hant'
    prefix = '' if home else '../'
    label = '語言' if zh else 'Language'
    language = ''.join(
        f'<span aria-current="page" lang="{key}">{name}</span>' if key == lang else
        f'<a lang="{key}" hreflang="{key}" href="{FILES[key]}">{name}</a>'
        for key, name in LANGS.items())
    alternate = '\n'.join(f'<link rel="alternate" hreflang="{key}" href="{f}">' for key, f in FILES.items())
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'">
<title>{escape(title)} · Kapp Studio</title>
{alternate}
<link rel="stylesheet" href="{prefix}assets/style.css">
</head>
<body>
<header><div class="wrap top">
<a class="brand" href="{prefix}{FILES[lang]}">{MARK}Kapp Studio</a>
<nav aria-label="{label}" class="language">{language}</nav>
</div></header>
<main class="wrap">{content}</main>
<footer class="wrap"><span>Kapp Studio</span><a href="mailto:{MAIL}">{MAIL}</a></footer>
</body>
</html>
"""


def home_page(lang):
    zh = lang == 'zh-Hant'
    title = '隱私權政策' if zh else 'Privacy policies'
    prompt = ('選擇一款 App，查看它會使用哪些資料，以及如何管理與刪除資料。' if zh else
              'Choose an app to see what data it uses and how to manage or delete it.')
    rows = []
    for slug, topics in APPS.items():
        name = load(slug, lang)[0]
        rows.append(f"""<li><a class="app" href="{slug}/{FILES[lang]}">
{icon(slug)}<span><strong>{escape(name)}</strong><span class="topic">{topics[0 if zh else 1]}</span></span>{ARROW}
</a></li>""")
    return page(lang, title, f"""
<div class="intro">
<div><span class="label">{PLATFORMS[lang]}</span>
<h1>{title}</h1><p>{prompt}</p></div>
<img src="assets/privacy.svg" class="illustration" width="210" height="154" alt="">
</div>
<ul class="apps">{''.join(rows)}</ul>""", home=True)


def policy_page(slug, lang):
    name, summary, sections = load(slug, lang)
    zh = lang == 'zh-Hant'
    title = '隱私權政策' if zh else 'Privacy Policy'
    back = '所有應用程式' if zh else 'All apps'
    index = '本頁內容' if zh else 'On this page'
    updated = '最後更新' if zh else 'Last updated'
    identifier = f'{"應用程式識別碼" if zh else "App ID"} · com.kappstudio.{slug}'
    platforms = PLATFORMS[lang]
    if slug in REBUILT_IDS:
        android, ios = REBUILT_IDS[slug]
        v = REBUILT_VERSIONS[slug]
        platforms += f' · {v}（Flutter 版）' if zh else f' · Version {v} (Flutter)'
        identifier = f'Android · {android}<br>iOS · {ios}'
    download = ''
    if slug in PLAY_URLS:
        label = f'在 Google Play 下載「{name}」' if zh else f'Get {name} on Google Play'
        download = f'<p><a href="{escape(PLAY_URLS[slug])}">{escape(label)}</a></p>'
    parts, links = [], []
    for n, (caption, paragraphs) in enumerate(sections, 1):
        anchor = 'contact' if n == len(sections) else f'section-{n}'
        links.append(f'<li><a href="#{anchor}">{escape(caption)}</a></li>')
        body = ''.join(f'<p>{inline(s)}</p>' for s in paragraphs)
        if anchor == 'contact':
            body += f'<a class="email" href="mailto:{MAIL}">{MAIL}</a>'
        parts.append(f'<section id="{anchor}"><h2>{escape(caption)}</h2>{body}</section>')
    return page(lang, f'{name} · {title}', f"""
<a class="back" href="../{FILES[lang]}">{ARROW}{back}</a>
<div class="heading">
{icon(slug, '../')}
<div><h1>{escape(name)}<span>{title}</span></h1>
<p>{platforms} <span aria-hidden="true">·</span> {updated} <time datetime="{POLICY_DATES[slug]}">{POLICY_DATES[slug]}</time></p>{download}</div>
</div>
<div class="layout">
<nav class="contents" aria-label="{index}"><strong>{index}</strong><ol>{''.join(links)}</ol></nav>
<article><p class="summary">{escape(summary)}</p>{''.join(parts)}
<p class="identifier">{identifier}</p></article>
</div>""")


if __name__ == '__main__':
    for language, filename in FILES.items():
        (DOCS / filename).write_text(home_page(language), encoding='utf-8')
        for app in APPS:
            (DOCS / app).mkdir(exist_ok=True)
            (DOCS / app / filename).write_text(policy_page(app, language), encoding='utf-8')
