"""透過未登入的 HTTPS 請求核對公開網站和本機內容。"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent / 'docs'
BASE = 'https://kuan31045.github.io/kappstudio-privacy/'


def verify(path):
    relative = path.relative_to(ROOT).as_posix()
    url = BASE + relative.removesuffix('index.html')
    with urlopen(Request(url, headers={'User-Agent': 'Kapp-Studio-Public-Site-Check'}), timeout=25) as response:
        assert response.status == 200 and response.geturl() == url, url
        if path.suffix == '.html':
            assert response.headers.get_content_type() == 'text/html', url
        assert response.read() == path.read_bytes(), f'公開檔案與本機不同 {url}'
    return url


if __name__ == '__main__':
    files = sorted(f for f in ROOT.rglob('*') if f.suffix in {'.html', '.svg', '.css', '.png'})
    assert len([f for f in files if f.suffix == '.html']) == 12
    with ThreadPoolExecutor(max_workers=4) as pool:
        for url in pool.map(verify, files):
            print('200 OK', url)
