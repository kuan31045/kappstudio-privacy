"""透過未登入的 HTTPS 請求核對公開網站和本機內容。"""
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request, urlopen
from build import APPS, DOCS, FILES

BASE = 'https://kuan31045.github.io/kappstudio-privacy/'


def verify(path):
    relative = path.relative_to(DOCS).as_posix()
    url = BASE + relative.removesuffix('index.html')
    with urlopen(Request(url, headers={'User-Agent': 'Kapp-Studio-Public-Site-Check'}), timeout=25) as response:
        assert response.status == 200 and response.geturl() == url, url
        if path.suffix == '.html':
            assert response.headers.get_content_type() == 'text/html', url
        assert response.read() == path.read_bytes(), f'公開檔案與本機不同 {url}'
    return url


if __name__ == '__main__':
    files = sorted(f for f in DOCS.rglob('*') if f.suffix in {'.html', '.svg', '.css', '.png'})
    expected = {DOCS / slug / name for slug in ('', *APPS) for name in FILES.values()}
    pages = {f for f in files if f.suffix == '.html'}
    assert pages == expected, f'首頁或政策頁清單不符 {pages ^ expected}'
    with ThreadPoolExecutor(max_workers=4) as pool:
        for url in pool.map(verify, files):
            print('200 OK', url)
