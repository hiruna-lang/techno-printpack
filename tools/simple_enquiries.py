"""Simple static Contact/Enquiry pages using the published company details.

Replaces only these two main regions and their page-specific assets. Existing
navigation, footer, product links, company data and other page bodies are retained.
"""
from html import escape
import json
from pathlib import Path
import re
from site_imagery import apply_site_imagery

ROOT = Path(__file__).resolve().parents[1]
PAGE_TITLES = {'contact': 'Contact Us', 'quotation': 'Enquiry'}
ENQUIRY_SCRIPTS = '<script defer src="assets/js/config.js"></script><script defer src="assets/js/enquiry.js?v=1"></script>'
PAGE_DESCRIPTIONS = {
    'contact': 'Contact Techno Industries at 227/1, Ghanarathana Mw, Raigama, Bandaragama. Call +94 38 225 7170 or email sampath, gayani or info at technoind.biz.',
    'quotation': 'Make a simple packaging enquiry to Techno Industries. Contact our team by telephone, email or WhatsApp with your name and message.',
}


def icon(name):
    return f'<i data-lucide="{name}" aria-hidden="true"></i>'


def phone_link(number):
    digits = re.sub(r'[^+\d]', '', number)
    return f'<a href="tel:{digits}">{escape(number)}</a>'


def contact_content():
    contact = json.loads((ROOT / 'assets/data/company-profile.json').read_text(encoding='utf-8'))['contact']
    address = escape(contact['address'])
    phones = phone_link(contact['telephone']) + phone_link(contact['mobile'])
    emails = ''.join(f'<a href="mailto:{escape(email)}">{escape(email)}</a>' for email in contact['emails'])
    map_url = contact['map']['directions_url']
    cards = (
        '<div class="contact-directory">'
        f'<article class="contact-detail-card">{icon("map-pin")}<h3>Our Location</h3><address>{address}</address></article>'
        f'<article class="contact-detail-card">{icon("phone")}<h3>Phone Number</h3><div class="contact-detail-links">{phones}</div></article>'
        f'<article class="contact-detail-card">{icon("mail")}<h3>Email Address</h3><div class="contact-detail-links">{emails}</div></article>'
        '</div>'
    )
    contact_list = (
        '<dl class="enquiry-contact-list">'
        f'<div><dt>{icon("map-pin")}Our Location</dt><dd><address>{address}</address></dd></div>'
        f'<div><dt>{icon("phone")}Phone Number</dt><dd>{phones}</dd></div>'
        f'<div><dt>{icon("mail")}Email Address</dt><dd>{emails}</dd></div>'
        '</dl>'
    )
    return cards, contact_list, map_url


def refine_enquiry_page(page, body):
    if page not in PAGE_TITLES:
        return body
    template = 'contact-simple.html' if page == 'contact' else 'enquiry-simple.html'
    content = (ROOT / 'tools/templates' / template).read_text(encoding='utf-8')
    cards, contact_list, map_url = contact_content()
    location = json.loads((ROOT / 'assets/data/company-profile.json').read_text(encoding='utf-8'))['contact']['map']
    return content.replace('{{CONTACT_CARDS}}', cards).replace('{{CONTACT_LIST}}', contact_list).replace('{{MAP_URL}}', escape(map_url)).replace('{{MAP_EMBED_URL}}', escape(location['embed_url']))


def update_current_pages():
    css = '<link rel="stylesheet" href="assets/css/enquiries.css?v=1">'
    for page in PAGE_TITLES:
        path = ROOT / f'{page}.html'
        before = path.read_text(encoding='utf-8')
        match = re.search(r'<main\b[^>]*>(.*?)</main>', before, flags=re.S)
        assert match, page
        after = before[:match.start(1)] + refine_enquiry_page(page, match[1]) + before[match.end(1):]
        if css not in after:
            after = after.replace('</head>', css + '</head>', 1)
        after = re.sub(r'<title>.*?</title>', '<title>' + PAGE_TITLES[page] + ' | Techno Industries</title>', after, count=1)
        for attribute, value in [('name="description"', PAGE_DESCRIPTIONS[page]), ('property="og:description"', PAGE_DESCRIPTIONS[page]), ('property="og:title"', PAGE_TITLES[page] + ' | Techno Industries')]:
            after = re.sub(r'(<meta ' + attribute + r' content=")[^"]*(")', lambda m: m[1] + escape(value) + m[2], after, count=1)
        if page == 'contact':
            after = re.sub(r'<script\b[^>]*src="assets/js/(?:contact|config)\.js(?:\?[^"]*)?"[^>]*></script>', '', after)
        else:
            after = re.sub(r'<script\b[^>]*src="assets/js/(?:quotation|enquiry|config)\.js(?:\?[^"]*)?"[^>]*></script>', '', after)
            first_library = '<script defer src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script>'
            assert first_library in after, 'Shared library anchor missing'
            after = after.replace(first_library, ENQUIRY_SCRIPTS + first_library, 1)
        after = apply_site_imagery(page, after)
        if after != before:
            path.write_text(after, encoding='utf-8')


if __name__ == '__main__':
    update_current_pages()
    print('Simplified Contact and Enquiry pages; published details and other pages preserved.')
