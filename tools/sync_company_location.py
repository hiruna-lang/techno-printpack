"""Update only the Contact map and directions from the verified business pin."""
from html import escape
import json
from pathlib import Path
import re

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]


def update_contact_map():
    location = json.loads((ROOT / 'assets/data/company-profile.json').read_text(encoding='utf-8'))['contact']['map']
    path = ROOT / 'contact.html'
    before = path.read_text(encoding='utf-8')
    soup = BeautifulSoup(before, 'html.parser')
    iframe = soup.select_one('.contact-map iframe')
    directions = soup.select_one('a.contact-directions')
    assert iframe is not None and directions is not None, 'Contact map elements missing'
    old_src = escape(iframe['src'])
    old_href = escape(directions['href'])
    after = before.replace(old_src, escape(location['embed_url']), 1).replace(old_href, escape(location['directions_url']), 1)
    after, count = re.subn(r'(<iframe\b[^>]*\btitle=")[^"]*(")', lambda m: m[1] + 'Techno Printpack / Techno Industries Ltd factory location' + m[2], after, count=1)
    assert count == 1
    after = after.replace('referrerpolicy="no-referrer-when-downgrade"', 'referrerpolicy="strict-origin-when-cross-origin"', 1)
    if after != before:
        path.write_text(after, encoding='utf-8')
    return after != before


if __name__ == '__main__':
    print('Updated Contact business map and directions.' if update_contact_map() else 'Contact map already matches the verified business pin.')
