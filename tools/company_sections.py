"""Client-requested company sections, shared by direct edits and the static builder.

The official vision stays verbatim. Mission and value descriptions are editorial
summaries of the supplied company profile; their provenance is recorded in JSON.
This module changes only About and Capabilities main content.
"""
from html import escape
import json
from pathlib import Path
from bs4 import BeautifulSoup
from site_imagery import apply_site_imagery

ROOT = Path(__file__).resolve().parents[1]
PAGE_DESCRIPTIONS = {
    'about': 'Meet Techno Industries: our company, vision, mission, core values and packaging services for businesses in Sri Lanka and international markets.',
    'capabilities': 'Explore Techno Industries packaging services: corrugated boards and boxes, custom structures, printing, finishing, specialty packaging and PVC formats.',
}


def icon(name):
    return f'<i data-lucide="{escape(name)}" aria-hidden="true"></i>'


def about_sections(profile):
    statements = ''.join(
        f'<article class="company-statement reveal" id="{key}" aria-labelledby="{key}-title">'
        f'<div class="company-statement-heading">{icon(symbol)}<h3 id="{key}-title">{title}</h3></div>'
        f'<p>{escape(profile[key])}</p></article>'
        for key, symbol, title in [('vision', 'goal', 'Our Vision'), ('mission', 'compass', 'Our Mission')]
    )
    values = ''.join(
        f'<article class="company-value reveal">{icon(value["icon"])}'
        f'<h3>{escape(value["name"])}</h3><p>{escape(value["description"])}</p></article>'
        for value in profile['core_values']
    )
    commitments = ''.join(f'<li>{icon("check")}<span>{escape(item)}</span></li>' for item in profile['commitments'])
    services = ''.join(f'<li>{icon(item["icon"])}<span>{escape(item["name"])}</span></li>' for item in profile['services'])
    return f'''
<section class="company-direction company-section" id="principles" aria-labelledby="direction-title">
  <div class="container">
    <div class="company-section-heading"><p class="eyebrow">OUR DIRECTION</p><h2 id="direction-title">Vision &amp; Mission</h2><p>What we work towards, and how we serve the businesses that rely on our packaging.</p></div>
    <div class="company-purpose-grid">{statements}</div>
  </div>
</section>
<section class="company-values company-section" id="core-values" aria-labelledby="values-title">
  <div class="container">
    <div class="company-section-heading"><p class="eyebrow">WHAT GUIDES US</p><h2 id="values-title">Our Core Values</h2><p>Quality, innovation and customer service guide our approach to every packaging requirement.</p></div>
    <div class="company-values-grid">{values}</div>
    <div class="company-commitments"><h3>Our commitments</h3><ul>{commitments}</ul></div>
  </div>
</section>
<section class="company-services company-section" id="our-services" aria-labelledby="services-preview-title">
  <div class="container company-services-layout">
    <figure class="company-services-photo"><img src="assets/media/factory-111A1554-1600.webp" srcset="assets/media/factory-111A1554-640.webp 640w, assets/media/factory-111A1554-1600.webp 1600w" sizes="(max-width: 768px) 100vw, 48vw" width="1600" height="1067" loading="lazy" decoding="async" alt="Techno Industries team working with corrugated cartons on the production floor"></figure>
    <div class="company-services-copy"><p class="eyebrow">WHAT WE DO</p><h2 id="services-preview-title">Our Services</h2><p>From boards and box structures to printing and finishing, we bring the packaging details together around your product.</p><ul class="company-service-list">{services}</ul><a class="button company-services-link" href="capabilities.html#our-services">Explore Our Services</a></div>
  </div>
</section>'''


def service_overview(profile):
    services = ''.join(
        f'<article class="company-service reveal" id="service-{item["id"]}">'
        f'{icon(item["icon"])}<div><h3>{escape(item["name"])}</h3><p>{escape(item["description"])}</p></div></article>'
        for item in profile['services']
    )
    return f'''<section class="company-service-overview company-section" id="our-services" aria-labelledby="services-title">
  <div class="container"><div class="company-section-heading"><p class="eyebrow">OUR SERVICES</p><h2 id="services-title">Packaging services for your business.</h2><p>Choose the materials, structure, print and finish your product needs. Our range brings together the following packaging services.</p></div><div class="company-services-grid">{services}</div></div>
</section>'''


def refine_company_page(page, body):
    if page not in ('about', 'capabilities'):
        return body
    profile = json.loads((ROOT / 'assets/data/company-profile.json').read_text(encoding='utf-8'))
    soup = BeautifulSoup(body, 'html.parser')
    if page == 'about':
        # Idempotent refinement: replace the old combined principles row and any
        # previous client sections, keeping photos, group details and leadership.
        for old in soup.select('.about-principles, .company-direction, .company-values, .company-services'):
            old.decompose()
        story = soup.select_one('#company-information')
        story.select_one('h2').string = 'Who We Are'
        story.select_one('h2')['id'] = 'who-we-are-title'
        story.select_one('.eyebrow').string = 'TECHNO INDUSTRIES'
        story.find_parent('section')['aria-labelledby'] = 'who-we-are-title'
        action = story.select_one('a.button')
        if action:
            action.string = 'Our Services'
            action['href'] = 'capabilities.html#our-services'
        insertion = soup.select_one('.about-company')
        for section in BeautifulSoup(about_sections(profile), 'html.parser').find_all('section', recursive=False):
            insertion.insert_after(section)
            insertion = section
        # The values now have a full section, so avoid repeating a second values
        # panel alongside the owner's existing photograph and company copy.
        for old in soup.select('.corp-leadership-focus'):
            old.decompose()
    else:
        for old in soup.select('.company-service-overview'):
            old.decompose()
        section = BeautifulSoup(service_overview(profile), 'html.parser').section
        soup.select_one('.capability-body').insert_before(section)
        heading = soup.select_one('.capability-heading .eyebrow')
        heading.string = 'OUR MANUFACTURING CAPABILITIES'
    return str(soup)


def update_current_pages():
    import re
    css = '<link rel="stylesheet" href="assets/css/company-story.css?v=1">'
    for page in ('about', 'capabilities'):
        path = ROOT / f'{page}.html'
        before = path.read_text(encoding='utf-8')
        match = re.search(r'<main\b[^>]*>(.*?)</main>', before, flags=re.S)
        assert match, page
        body = refine_company_page(page, match[1])
        after = before[:match.start(1)] + body + before[match.end(1):]
        if css not in after:
            after = after.replace('</head>', css + '</head>', 1)
        description = PAGE_DESCRIPTIONS[page]
        after = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m[1] + description + m[2], after, count=1)
        after = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m[1] + description + m[2], after, count=1)
        after = apply_site_imagery(page, after)
        if after != before:
            path.write_text(after, encoding='utf-8')


if __name__ == '__main__':
    update_current_pages()
    print('Updated About and Capabilities company sections; other page bodies preserved.')
