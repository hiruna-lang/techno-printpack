"""Replace catalogue visuals only; preserve products, filters and enquiry links."""
from html import escape
import json
from pathlib import Path
import re
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
SIZES = '(max-width: 768px) calc((100vw - 44px) / 2), (max-width: 1100px) calc((100vw - 80px) / 2), 400px'


def image_markup(image, sizes=SIZES):
    return (
        f'<img src="{escape(image["src"])}" srcset="{escape(image["srcset"])}" '
        f'sizes="{escape(sizes)}" width="{image["width"]}" height="{image["height"]}" '
        f'alt="{escape(image["alt"])}" loading="lazy" decoding="async">'
    )


def apply_catalogue_images(body):
    manifest = json.loads((ROOT / 'assets/data/catalogue-images.json').read_text(encoding='utf-8'))
    cards = BeautifulSoup(body, 'html.parser').select('.catalogue-card')
    names = [card.h3.get_text(' ', strip=True) for card in cards]
    assert len(names) == len(manifest['images']) == 10, 'Unexpected catalogue products'
    assert set(names) == set(manifest['images']), 'Unmapped catalogue product'
    visuals = iter(names)

    def replace_card(_):
        image = manifest['images'][next(visuals)]
        return '<div class="catalogue-card-image is-packshot">' + image_markup(image) + '</div>'

    body, count = re.subn(r'<div class="catalogue-card-image(?: [^"]*)?">.*?</div>', replace_card, body, flags=re.S)
    assert count == 10, f'Expected ten image areas, found {count}'
    pvc_image = image_markup(manifest['images']['PVC Boxes'], '(max-width: 768px) calc(100vw - 32px), 560px')
    body, count = re.subn(r'<div class="profile-pvc-example(?: [^"]*)?">.*?</div>', lambda _: '<div class="profile-pvc-example is-packshot">' + pvc_image + '</div>', body, count=1, flags=re.S)
    assert count == 1, 'PVC detail image missing'
    body, count = re.subn(r'<p class="profile-image-note">.*?</p>', lambda _: '<p class="profile-image-note">' + escape(manifest['note']) + '</p>', body, count=1, flags=re.S)
    assert count == 1, 'Catalogue image note missing'
    return body


def update_current_products():
    path = ROOT / 'products.html'
    before = path.read_text(encoding='utf-8')
    match = re.search(r'<main\b[^>]*>(.*?)</main>', before, flags=re.S)
    assert match, 'Products main missing'
    body = apply_catalogue_images(match[1])
    after = before[:match.start(1)] + body + before[match.end(1):]
    if after != before:
        path.write_text(after, encoding='utf-8')


if __name__ == '__main__':
    update_current_products()
    print('Updated ten catalogue images and the PVC detail image; product facts and links preserved.')
