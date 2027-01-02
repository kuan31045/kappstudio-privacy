"""核對兩個語言版本、靜態資源、信箱與每一頁的連結。"""
from html.parser import HTMLParser
from urllib.parse import urlsplit
from build import (APPS, CATALOG_VERSIONS, CLOUDFLARE_POLICY, DOCS, FILES,
                   HOST_POLICY, MAIL, PLATFORMS, PLAY_URLS, REBUILT_IDS,
                   REBUILT_VERSIONS, home_page, load, policy_page)


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        props = dict(attrs)
        self.tags.append(tag)
        if 'id' in props:
            assert props['id'] not in self.ids, props
            self.ids.add(props['id'])
        if tag in ('img', 'a', 'link'):
            self.links.append(props['src' if tag == 'img' else 'href'])
        if tag == 'img':
            assert 'alt' in props


def check(path, expected):
    html = path.read_text(encoding='utf-8')
    assert html == expected, f'{path} 需重新執行 build.py'
    page = Page()
    page.feed(html)
    assert page.tags.count('h1') == 1
    assert not {'script', 'form', 'iframe'}.intersection(page.tags)
    assert 'play.google.com/console' not in html
    assert 'Kapp Studio' in html
    assert f'mailto:{MAIL}' in page.links
    play_url = PLAY_URLS.get(path.parent.name)
    if play_url:
        assert page.links.count(play_url) == 1, path
    for item in page.links:
        url = urlsplit(item)
        if url.scheme == 'https':
            cloudflare = path.parent.name == 'trainschedule' or path.parent.name in CATALOG_VERSIONS
            assert ((cloudflare and item == CLOUDFLARE_POLICY) or item in (HOST_POLICY, play_url)
                    or url.hostname in ('developers.google.com', 'policies.google.com'))
        elif url.scheme == 'mailto':
            assert url.path == MAIL
        elif url.fragment:
            assert not url.path and url.fragment in page.ids
        else:
            target = (path.parent / url.path).resolve()
            assert not url.scheme and target.is_relative_to(DOCS) and target.is_file(), (path, item)
    return page


if __name__ == '__main__':
    assert set(FILES) == {'zh-Hant', 'en'}
    assert CATALOG_VERSIONS.keys() <= APPS.keys()
    assert REBUILT_IDS.keys() == REBUILT_VERSIONS.keys()
    assert REBUILT_IDS.keys() <= PLAY_URLS.keys()
    for slug, link in PLAY_URLS.items():
        android = REBUILT_IDS[slug][0] if slug in REBUILT_IDS else f'com.kappstudio.{slug}'
        assert slug in APPS and link == f'https://play.google.com/store/apps/details?id={android}', slug
    for lang, name in FILES.items():
        home = check(DOCS / name, home_page(lang))
        assert PLATFORMS[lang] in (DOCS / name).read_text(encoding='utf-8')
        for slug in APPS:
            assert f'{slug}/{name}' in home.links
            page = check(DOCS / slug / name, policy_page(slug, lang))
            assert '#contact' in page.links and f'../{name}' in page.links
            assert all(page.links.count(filename) >= (1 if filename == name else 2)
                       for filename in FILES.values())
            html = (DOCS / slug / name).read_text(encoding='utf-8')
            assert PLATFORMS[lang] in html
            assert f'assets/{slug}.png' in home.links and f'../assets/{slug}.png' in page.links
            if slug in REBUILT_IDS:
                android, ios = REBUILT_IDS[slug]
                assert f'Android · {android}<br>iOS · {ios}</p>' in html, (slug, lang)
            else:
                assert 'com.kappstudio.' + slug in html
            assert HOST_POLICY in page.links and f'lang="{lang}"' in html
            # 逐款核對正文，不以頁首的共用平台名稱代替資料處理說明。
            _, summary, sections = load(slug, lang)
            content = ' '.join([summary, *(p for _, paras in sections[:-2] for p in paras)])
            assert 'Android' in content and 'iOS' in content, (slug, lang)
            if slug in REBUILT_IDS:
                assert REBUILT_VERSIONS[slug] in summary and 'Flutter' in html, (slug, lang)
                caption, paragraphs = sections[-3]
                if slug == 'dice':
                    assert caption == ('系統備份' if lang == 'zh-Hant' else 'System backups')
                    assert len(paragraphs) == 2 and 'Android' in paragraphs[0] and 'iOS' in paragraphs[1]
                    assert 'Lottie' in content and 'audioplayers' in content
                    assert ('固定使用淺色' if lang == 'zh-Hant' else 'fixed light appearance') in content
                    assert '手動切換後' not in html and 'it stores your preference' not in html
                else:
                    assert caption in ('顯示偏好與系統備份', 'Appearance and system backups')
            if slug == 'trainschedule':
                assert 'TDX' in content and '1.0.9' in content and slug in PLAY_URLS
                assert 'Cloudflare Workers' in content and CLOUDFLARE_POLICY in page.links
            if slug in CATALOG_VERSIONS:
                assert page.links.count(CLOUDFLARE_POLICY) == 1, (slug, lang)
                terms = ['Cloudflare Pages', 'HTTPS', 'JSON', 'INTERNET', 'Google Play', 'App Store']
                terms += (['已安裝的 App 清單', '快取', '裝置', '自動備份'] if lang == 'zh-Hant' else
                          ['installed apps', 'cache', 'device', 'automatic backups'])
                assert all(term in content for term in terms), (slug, lang)
                assert any(CATALOG_VERSIONS[slug] in caption and 'App' in caption
                           for caption, _ in sections), (slug, lang)
                if slug in ('imagecompressor', 'imageresizer', 'phototopdf', 'pdfcompressor'):
                    assert ('內建清單' if lang == 'zh-Hant' else 'Built-in list') in html, (slug, lang)
                if slug not in REBUILT_IDS and slug != 'tickfinch':
                    assert ('深色主題與備份' if lang == 'zh-Hant' else 'Dark theme and backups') in html
                    disabled = '停用系統自動雲端備份' if lang == 'zh-Hant' else 'disables automatic cloud backups'
                    assert (disabled in content) == (slug not in ('phototopdf', 'tallylist')), (slug, lang)
            if slug == 'phototopdf':
                assert 'VisionKit' in content and 'ML Kit' in content
        print(f'{lang} 首頁、{len(APPS)} 款政策、站內連結、語言互連及聯絡信箱核對通過')
