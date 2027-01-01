"""從雙語政策文字產生靜態網頁，所有站內連結皆使用相對路徑。"""
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / 'docs'
MAIL = 'kuanappstudio@gmail.com'
POLICY_DATES = {
    'quickqr': '2026-12-30',
    'tempointerval': '2026-12-30',
    'tallylist': '2027-01-01',
    'pocketlevel': '2026-12-30',
    'phototopdf': '2027-01-01',
    'tickfinch': '2027-01-01',
    'imagecompressor': '2027-01-01',
    'pdfcompressor': '2027-01-01',
    'imageresizer': '2027-01-01',
    'unitconverter': '2027-01-01',
    'imageconverter': '2027-01-01',
    'photoprivacy': '2027-01-01',
    'trainschedule': '2027-01-01',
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
    'trainschedule': 'https://play.google.com/store/apps/details?id=com.kappstudio.trainschedule',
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
<p>{PLATFORMS[lang]} <span aria-hidden="true">·</span> {updated} <time datetime="{POLICY_DATES[slug]}">{POLICY_DATES[slug]}</time></p>{download}</div>
</div>
<div class="layout">
<nav class="contents" aria-label="{index}"><strong>{index}</strong><ol>{''.join(links)}</ol></nav>
<article><p class="summary">{escape(summary)}</p>{''.join(parts)}
<p class="identifier">{'應用程式識別碼' if zh else 'App ID'} · com.kappstudio.{slug}</p></article>
</div>""")


if __name__ == '__main__':
    for language, filename in FILES.items():
        (DOCS / filename).write_text(home_page(language), encoding='utf-8')
        for app in APPS:
            (DOCS / app).mkdir(exist_ok=True)
            (DOCS / app / filename).write_text(policy_page(app, language), encoding='utf-8')
