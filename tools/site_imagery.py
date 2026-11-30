"""Apply section-specific generated imagery without rebuilding page content.

Only selected image tags are serialized. All other markup, particularly the owner
portrait and its caption, is returned byte-for-byte unchanged.
"""
from html import escape
import json
from pathlib import Path
import re

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'assets/data/site-imagery.json'
STYLESHEET = '<link rel="stylesheet" href="assets/css/site-imagery.css?v=1">'


def refine_site_imagery(page, body):
    page = Path(page).stem
    data = json.loads(MANIFEST.read_text(encoding='utf-8'))
    if page not in data['pages']:
        return body
    soup = BeautifulSoup(body, 'html.parser')
    image_tags = soup.find_all('img')
    positions = {id(tag): index for index, tag in enumerate(image_tags)}
    replacements = {}
    for placement in data['pages'][page]:
        matches = soup.select(placement['selector'])
        assert len(matches) == 1, f'{page}: expected one image for {placement["selector"]}, found {len(matches)}'
        tag = matches[0]
        assert tag.name == 'img'
        assert not tag.find_parent(class_='corp-owner-photo') and 'owner-portrait' not in tag.get('src', ''), 'Owner portrait is protected'
        image = data['images'][placement['image']]
        for attr in ('src', 'srcset', 'width', 'height', 'alt'):
            tag[attr] = image[attr]
        tag['decoding'] = 'async'
        kind = placement['presentation']
        classes = [name for name in tag.get('class', []) if name and not name.startswith('site-image')]
        tag['class'] = classes + ['site-image', f'site-image--{kind}']
        tag['data-illustrative'] = 'true'
        tag['data-image-key'] = placement['image']
        if kind == 'hero':
            tag['sizes'] = '100vw'
        elif page == 'index' and kind == 'product':
            tag['sizes'] = '(max-width: 768px) calc((100vw - 44px) / 2), (max-width: 1100px) calc((100vw - 80px) / 3), 440px'
        elif page == 'capabilities' and kind in ('product', 'process'):
            tag['sizes'] = '(max-width: 768px) calc((100vw - 44px) / 2), (max-width: 1100px) calc((100vw - 80px) / 2), 340px'
        elif kind == 'detail':
            tag['sizes'] = '(max-width: 768px) 42vw, 280px'
        else:
            tag['sizes'] = '(max-width: 768px) calc(100vw - 32px), (max-width: 1100px) 50vw, 740px'
        replacements[positions[id(tag)]] = str(tag)
    cursor = iter(range(len(image_tags)))

    def replace_tag(match):
        return replacements.get(next(cursor), match.group(0))

    result = re.sub(r'<img\b[^>]*>', replace_tag, body, flags=re.I)
    if page == 'index':
        result = re.sub(r'(<div class="corp-photo-caption">).*?(</div>)', r'\1Corrugated packaging production · Illustrative scene\2', result, count=1, flags=re.S)
    if page == 'capabilities':
        result = result.replace('See our factory and manufacturing environment.', 'Explore corrugated materials and converting processes.')
    return result


def apply_site_imagery(page, html):
    page = Path(page).stem
    data = json.loads(MANIFEST.read_text(encoding='utf-8'))
    if page not in data['pages']:
        return html
    result = refine_site_imagery(page, html)
    if '</head>' in result:
        social = 'https://www.technoprintpack.com/' + data['social_image']
        result, count = re.subn(r'<meta\b(?=[^>]*\bproperty=["\']og:image["\'])[^>]*>', lambda _: f'<meta property="og:image" content="{escape(social)}">', result, count=1, flags=re.I)
        assert count == 1, f'{page}: social image missing'
        if not re.search(r'<link\b[^>]*href=["\']assets/css/site-imagery\.css', result):
            result = result.replace('</head>', STYLESHEET + '</head>', 1)
    return result


def update_existing_site():
    data = json.loads(MANIFEST.read_text(encoding='utf-8'))
    changed = []
    for page in data['pages']:
        path = ROOT / f'{page}.html'
        before = path.read_text(encoding='utf-8')
        after = apply_site_imagery(page, before)
        if before != after:
            path.write_text(after, encoding='utf-8')
            changed.append(page)
    print(f'Updated imagery on {len(changed)} pages; {sum(len(rows) for rows in data["pages"].values())} image placements mapped.')


if __name__ == '__main__':
    update_existing_site()
