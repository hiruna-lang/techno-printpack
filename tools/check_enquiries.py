"""Check the simplified static Contact and Enquiry pages without sending messages."""
import json
from pathlib import Path
import sys
from urllib.parse import parse_qs, urlparse
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
BASE = (sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8765').rstrip('/')
profile = json.loads((ROOT / 'assets/data/company-profile.json').read_text(encoding='utf-8'))
errors, posts = [], []
draft_interceptor = '''(() => {
  window.testDrafts = [];
  const nativeClick = HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click = function() {
    if (this.href.startsWith('mailto:') || this.href.startsWith('https://wa.me/')) {
      window.testDrafts.push({href: this.href, target: this.target, rel: this.rel});
      return;
    }
    return nativeClick.call(this);
  };
})();'''


def check_details(page):
    for email in profile['contact']['emails']:
        assert page.locator(f'main a[href="mailto:{email}"]').count() == 1, email
    for key in ('telephone', 'mobile'):
        digits = profile['contact'][key].replace(' ', '')
        assert page.locator(f'main a[href="tel:{digits}"]').count() == 1, digits
    assert profile['contact']['address'] in page.locator('main').inner_text()


with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    context = browser.new_context(reduced_motion='reduce')
    context.add_init_script(draft_interceptor)
    page = context.new_page()
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.on('request', lambda r: posts.append(r.url) if r.url.startswith(BASE) and r.method != 'GET' else None)
    for width in [320, 375, 430, 768, 1024, 1440, 1920]:
        page.set_viewport_size({'width': width, 'height': 1000})
        for name in ('contact', 'quotation'):
            page.goto(f'{BASE}/{name}.html', wait_until='domcontentloaded')
            assert not page.evaluate('document.documentElement.scrollWidth > innerWidth'), (name, width)
            check_details(page)
            assert page.locator('h1').is_visible()
            if name == 'contact':
                assert page.locator('main form').count() == 0
                assert page.locator('.contact-detail-card').count() == 3
                assert page.locator('iframe[loading="lazy"]').count() == 1
                assert page.locator('.contact-map iframe').get_attribute('src') == profile['contact']['map']['embed_url']
                assert page.locator('.contact-directions').get_attribute('href') == profile['contact']['map']['directions_url']
            else:
                assert page.locator('form input, form textarea').evaluate_all('(es)=>es.map(e=>e.name)') == ['name', 'email', 'phone', 'message']
                assert page.locator('form select, #enquiry-preview, #contact-preview, #copy-enquiry').count() == 0
                assert page.locator('form [required]').count() == 3
                for element in page.locator('form input, form textarea, form button:visible').all():
                    box = element.bounding_box()
                    assert box['width'] > 0 and box['height'] >= 44
                    assert box['x'] >= 0 and box['x'] + box['width'] <= width + 1
    print('PASS: both pages at seven widths, published contacts, four-field form, no advanced controls or overflow.')

    page.set_viewport_size({'width': 375, 'height': 1000})
    page.goto(BASE + '/quotation.html', wait_until='domcontentloaded')
    page.locator('form button[type=submit]').click()
    assert page.locator('form [aria-invalid=true]').count() == 3
    assert page.locator('#enquiry-name').evaluate('(e)=>e===document.activeElement')
    assert page.evaluate('testDrafts.length') == 0
    page.locator('#enquiry-name').fill('Website QA & Review')
    page.locator('#enquiry-email').fill('invalid-email')
    page.locator('#enquiry-message').fill('A packaging enquiry & a second line.\nPlease contact me.')
    page.locator('form button[type=submit]').click()
    assert page.locator('#enquiry-email').get_attribute('aria-invalid') == 'true'
    page.locator('#enquiry-email').fill('qa+enquiry@example.com')
    page.locator('#enquiry-phone').fill('not a phone')
    page.locator('form button[type=submit]').click()
    assert page.locator('#enquiry-phone').get_attribute('aria-invalid') == 'true'
    page.locator('#enquiry-phone').fill('')
    page.locator('form button[type=submit]').click()
    draft = page.evaluate('testDrafts.at(-1)')
    parsed = urlparse(draft['href'])
    assert parsed.scheme == 'mailto' and parsed.path == 'info@technoind.biz'
    contents = parse_qs(parsed.query)['body'][0]
    for text in ['Website QA & Review', 'qa+enquiry@example.com', 'Contact number: Not provided', 'enquiry & a second line.\nPlease contact me.']:
        assert text in contents, text
    assert 'Continue in your email app' in page.locator('#enquiry-status').inner_text()
    assert page.locator('#enquiry-message').input_value()
    page.locator('#enquiry-whatsapp').click()
    draft = page.evaluate('testDrafts.at(-1)')
    configured = page.evaluate('window.TECHNO_CONFIG.whatsappNumber')
    assert urlparse(draft['href']).path == '/' + configured
    assert parse_qs(urlparse(draft['href']).query)['text'][0] == contents
    assert draft['target'] == '_blank' and 'noopener' in draft['rel']
    assert 'Continue in WhatsApp' in page.locator('#enquiry-status').inner_text()
    assert page.evaluate('localStorage.length') == 0
    print('PASS: empty/invalid fields, optional phone, encoded email/WhatsApp handoff, no false sent confirmation or stored data.')

    product_soup = BeautifulSoup((ROOT / 'products.html').read_text(encoding='utf-8'), 'html.parser')
    links = [a['href'] for a in product_soup.select('.catalogue-card > a')]
    assert len(links) == 10
    for width in [375, 1440]:
        page.set_viewport_size({'width': width, 'height': 1000})
        for href in links:
            product = parse_qs(urlparse(href).query)['type'][0]
            page.goto(BASE + '/' + href, wait_until='domcontentloaded')
            assert product in page.locator('#enquiry-message').input_value()
    print('PASS: all ten product-card enquiry links preserve product context on mobile and desktop.')

    disabled_context = browser.new_context(reduced_motion='reduce')
    disabled_context.route('**/assets/js/config.js', lambda route: route.fulfill(content_type='application/javascript', body="window.TECHNO_CONFIG={whatsappNumber:'',enquiryEmail:'info@technoind.biz'};"))
    disabled = disabled_context.new_page()
    disabled.goto(BASE + '/quotation.html', wait_until='domcontentloaded')
    assert not disabled.locator('#enquiry-whatsapp').is_visible()
    assert 'WhatsApp' not in disabled.locator('#enquiry-send-note').inner_text()
    nojs_context = browser.new_context(java_script_enabled=False)
    nojs = nojs_context.new_page()
    nojs.goto(BASE + '/quotation.html', wait_until='domcontentloaded')
    assert nojs.locator('form').get_attribute('action') == 'mailto:info@technoind.biz'
    assert nojs.locator('form').get_attribute('novalidate') is None
    assert nojs.locator('form a[href="mailto:info@technoind.biz"]').is_visible()
    browser.close()
    assert not errors, errors
    assert not posts, posts
print('PASS: configuration fallback, no-JavaScript contacts/native validation, no site submissions and no JavaScript exceptions. No messages sent.')
