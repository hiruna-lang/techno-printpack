# Techno Industries website

Eight frontend-only packaging-company pages built in this workspace, with a separate existing Green Techno Farm site under `farm/`. HTML, CSS and vanilla JavaScript deploy directly to standard static hosting. No backend, database or form storage is required.

## Current content source

The user-supplied **Technopack 2.pdf** is the primary source for packaging-company facts. All 13 pages were reviewed. See `COMPANY-CONTENT-AUDIT.md` for the page-by-page reconciliation and editorial limits.

`assets/data/company-profile.json` contains the normalized facts: Techno Industries identity, company vision, three group companies, eight industries, ten products, six flute options, five board options, ten carton structures, PVC formats, printing methods, finishes and contact details.

`tools/company_profile_content.py` applies this content last in the shared builder. It supersedes earlier web-derived draft copy while retaining the reference designs. Edit the JSON and this module for future factual updates. The original PDF at `E:/Technopack 2.pdf` and the original photos under `images/` were not modified.

## Pages and preview

- `index.html`: Home, with a six-image automatic packaging carousel.
- `about.html`: Who We Are, Vision & Mission, Core Values, services introduction, leadership and group details.
- `products.html`: Ten product lines, category filters, carton structures and PVC formats.
- `capabilities.html`: Six packaging service groups, with printing, die-cutting, structures, finishing, flutes and board options.
- `industries.html`: The eight sectors listed in the profile.
- `quality.html`: Source-backed certification/material statements and documentation requests.
- `quotation.html`: Simple Enquiry page with name, email, optional contact number and message.
- `contact.html`: Published address, two telephone numbers, three email addresses, map and a link to the Enquiry page.

Gallery has been removed from public pages, header, footer and sitemap. The original photos remain available. The existing Farm site and its navigation link are preserved.

### Company sections requested by the client

The About Us submenu links directly to Who We Are, Vision & Mission, Core Values, Our Services and Certifications & Documentation. Who We Are uses `about.html#company-information`; direction and values use `#principles` and `#core-values`. The About page introduces all six service groups using an actual production photograph. `capabilities.html#our-services` provides the service overview before the existing manufacturing details. The homepage company summary and all ten page headers/footers use the same terminology.

The vision retains the wording from the supplied profile. The mission is newly drafted website copy based on the profile's company overview, quality focus and commitments; the PDF did not supply a separate mission statement. Core-value descriptions explain the documented focus areas of Quality, Innovation and Customer Service. `content_provenance` in `assets/data/company-profile.json` distinguishes source wording from these editorial summaries. Service groups are drawn from profile pages 7–13; no additional manufacturing, testing or certification claims were added.

Edit the content in `assets/data/company-profile.json`, the section renderer in `tools/company_sections.py` and the scoped layout in `assets/css/company-story.css`. Run `python tools/company_sections.py` to refresh only the About and Capabilities main content and metadata. The full builder also applies this renderer. Do not run the full builder over independent page edits merely to update these sections. Existing owner/group sections, products, quality information and enquiry functionality are retained.

Preview with VS Code Live Server, open `index.html` directly, or run:

```powershell
python -m http.server 8765 --bind 127.0.0.1
```

Visit http://127.0.0.1:8765/. Internet access loads Google Fonts, pinned GSAP/ScrollTrigger, Swiper, Lucide and the map embed. Content has font fallbacks and remains readable without those libraries.

## Authoring structure

- `assets/css/`: shared design system, responsive rules, page reference styles, navigation and `company-profile.css`.
- `assets/js/`: shared navigation/autoplay/filters, animation, quotation and contact behavior.
- `assets/media/`: optimized photos, vector structure illustrations and PDF-derived assets in `profile/`.
- `assets/data/company-profile.json`: source facts and product categories.
- `tools/build_site.py`: shared static-page builder; Python is an optional authoring tool, not a hosting dependency.
- `tools/*_reference.py`: page compositions based on the user's visual references.
- `tools/navigation.py`: About/Industries dropdowns, rendered by the shared header.
- `tools/company_profile_content.py`: final source-aligned content and quotation choices.

Run `python tools/build_site.py` after authoring. It overwrites the eight main HTML files, sitemap, robots file and selected generated assets. Keep persistent edits in the appropriate source module. Do not run the earlier migration/enable scripts for routine edits. Farm authoring uses its own existing scripts and is not regenerated by the packaging builder.

## Navigation and images

About Us and the existing Industries item have dropdowns. Other header items are direct links. The shared white navigation uses navy dropdown introductions, gold icon accents, short link descriptions and one consistent active-page underline. Desktop supports pointer intent, click, Tab, arrows, Home/End and Escape; mobile uses an animated menu button and expandable sections. About links open their relevant details. The Farm company link opens `farm/index.html`; Grand Techno remains the existing unconfigured company button.

`tools/navigation_markup.py` is the shared header source. Edit its labels, descriptions or destinations, then run `python tools/sync_navigation.py` to update only the headers of the eight main company pages. `python tools/sync_navigation.py --check` checks that they match. The source builder reads the same renderer through `tools/navigation.py`; avoid rebuilding complete pages over independent direct HTML edits.

`assets/css/navigation.css` loads last so all pages share the same navigation design. It uses CSS opacity/transform transitions, staggered link reveals, a grid accordion and reduced-motion overrides. `assets/js/navigation.js` loads before optional third-party libraries and provides submenu states, closed-panel `inert`, mobile focus wrapping, outside dismissal and back/forward restoration. A normal initial page-load event does not dismiss an already opened menu. Header heights stay 79px on desktop/tablet and 69px on mobile; sticky state changes the shadow without scaling the logo or shifting content. Without JavaScript the mobile navigation stays expanded in normal document flow, and desktop dropdowns remain available through hover or keyboard focus.

Run `python tools/check_navigation.py http://127.0.0.1:8765` against a local static preview to check responsive layouts, keyboard/touch controls, submenu destinations, reduced motion and the no-JavaScript fallback. Navigation refreshes preserve page bodies, hero/carousel content and footers.

The packaging-site logo is the actual Techno Industries wordmark extracted from the PDF, stored at `assets/media/profile/company-logo.png`. The footer places it on white for contrast. The older generated logo files remain in the repository but are not used by the main header/footer.

Original company images under `images/` remain untouched. Existing 640px/1600px WebP derivatives support responsive images. All 28 supplied packaging CR3 photos were properly developed through rawpy/LibRaw before web encoding. `assets/media/inventory.json` records the original asset inventory.

`assets/media/profile/` contains examples extracted from the company profile, labelled as examples rather than specific stock packshots. Original vector diagrams are labelled as illustrations. Replace them with approved product packshots when available, updating alt text, dimensions and captions.

### Product catalogue images

All ten catalogue cards now use coordinated, photorealistic illustrative product packshots in `assets/media/catalogue/`. The matching PVC image also appears in the separate PVC range section. The original factory photographs, profile extracts and vector illustrations are preserved. The new images illustrate product categories; they are not photographs of approved company stock or evidence of a material certification. One short note below the grid explains their illustrative role.

`assets/data/catalogue-images.json` maps each existing product name to its image, descriptive alt text and responsive 480px/960px WebP sources. PNG masters are retained beside the web exports. `tools/catalogue-packshot-generation.json` records all exact prompts, selected paths and export metadata from the built-in image-generation tool. Product names, descriptions, categories, specifications and enquiry links are unchanged.

The `.is-packshot` rules in `assets/css/products.css` centre each image with `object-fit: contain`, a white surface and no cropping or hover zoom. The existing two-column mobile catalogue remains intact. Edit the mapping, then run `python tools/catalogue_images.py` to update only the product image areas and their note. The same final image pass is included in the static builder; do not rebuild the whole site just to update catalogue images.

The six homepage product images change every five seconds with a stationary 1.2-second crossfade. There are no carousel arrows, dots or manual controls. The heading, description and CTA buttons stay fixed. Autoplay and in-flight fades pause when the tab is inactive or the hero is offscreen; reduced-motion visitors see a static image. The first image remains visible without JavaScript.

## Contact and enquiries

The Contact page presents the company?s published address, both phone numbers and all three email addresses as clear, clickable contact cards. It retains the location map and links to the separate Enquiry page. There is no form on Contact.

`quotation.html` is now the simple Enquiry page, preserving all existing incoming links. It asks only for name, email, an optional contact number and a message. Quantity, dimensions, product/material selectors, printing fields and the preview/copy panel have been removed at the client?s request. A product-card link still uses its existing `?type=` value to prefill the message. No database or backend is involved.

The Email Enquiry button opens a formatted email draft; the optional WhatsApp button opens a formatted chat message. Visitors review and send in their chosen app. The page does not claim an enquiry was sent by the website, and fields remain available after handoff. Validation covers required name/email/message, email format and an optional telephone number. Without JavaScript, direct contact links and a native email-form fallback remain available.

`assets/js/config.js` controls the recipient inbox and WhatsApp number. The current configuration is preserved: `info@technoind.biz` and `94777777648`. To hide WhatsApp, set `whatsappNumber` to an empty string; no number is invented as a fallback. The PDF?s source flags remain unchanged. Business hours and social profiles are not supplied. The map searches the published address; the page advises visitors to contact the team for directions.

The two page templates are `tools/templates/contact-simple.html` and `tools/templates/enquiry-simple.html`. The published details are read from `assets/data/company-profile.json` by `tools/simple_enquiries.py`. The layout is in `assets/css/enquiries.css` and validation/app handoff is in `assets/js/enquiry.js`, loaded before optional animation libraries. Run `python tools/simple_enquiries.py` to refresh just these two main regions and their page-specific metadata/assets. The static builder applies the same renderer; the full builder was not run for this update.

## Deploy

Upload the eight main HTML files, `assets/`, `sitemap.xml` and `robots.txt` to the document root. Include `farm/` and its referenced assets if deploying the existing Farm site too. Do not upload `.git`, `tmp/`, original RAW photos or development `tools/`. Keep file casing unchanged.

Canonicals, Open Graph metadata, sitemap and organization data use `https://www.technoprintpack.com/`. Update all of them if the final deployed domain changes. Enable HTTPS, compression and suitable static caching through the host. Set permanent redirects from legacy PHP URLs to the relevant HTML pages. No public hosting configuration was changed by this local update.

## Verification

With a preview server running, use the focused checks for the current interfaces:

```powershell
python tools/check_enquiries.py http://127.0.0.1:8765
python tools/check_hero.py http://127.0.0.1:8765
python tools/check_navigation.py http://127.0.0.1:8765
```

The enquiry check covers Contact and Enquiry at seven widths, published details, required-field validation, formatted email/WhatsApp handoff, all ten product contexts, no-JavaScript fallback, no false sent confirmation, and no local message submission/storage. Messaging app openings are intercepted in testing; no enquiries are sent. The older contact/company-profile migration checks assumed the retired advanced forms and are not current enquiry checks. Avoid a full-site rebuild for a focused content or form update.

Lighthouse scores have not been measured and are not guaranteed. Hosting, third-party fonts/libraries/maps and network conditions affect final performance.

### Original hero video asset
The previously supplied video remains preserved in `assets/video/`; the current homepage displays the six corrugated packaging images instead.

### Reference-led corporate refresh
The current presentation follows the conventional corporate layout direction of https://synergyiso.lk/, adapted to Techno Industries branding and verified packaging content. The final composition is in `tools/corporate_refresh.py`, loaded after the company profile layer. Shared page rules are in `assets/css/corporate-refresh.css`, with additional homepage and footer styles loaded afterwards. The homepage has open industry, company, product, manufacturing and contact sections. All eight packaging pages share the refined navigation and corporate footer. The Farm site remains independent. Update authoring sources alongside the rendered HTML; avoid rebuilding over independent direct page edits.

### Owner photograph
The user identified `factory-111A1078-1600.webp` as the company owner's photograph. The About page now includes it in the Leadership section (`about.html#leadership`). A separate, gently brightened and colour-balanced version was made using the built-in image editing tool. Original RAW and WebP files remain untouched. The enhanced master is `assets/media/owner-portrait-master.png`; responsive website exports are `owner-portrait-1600.webp` and `owner-portrait-640.webp` in the same directory. The exact edit prompt is recorded in `tools/owner-portrait-edit-notes.txt`. No name, personal message or additional professional title was supplied or invented.

### Packaging and process photography (current)

The eight main packaging pages use seven new generated photographic scenes for corrugated materials, converting production, printed cartons, specialty formats, printing, custom structures and inspection. The homepage solution cards also reuse an accepted corrugated catalogue packshot. The final mapping replaces 21 old photo placements and the eight Open Graph images. Original company photographs and earlier generated files remain preserved; the owner portrait, official logos/marks, six-frame hero carousel, current catalogue and Farm/Grand Techno imagery are unchanged.

The selected PNG masters and 640px, 960px and 1586px WebPs are in `assets/media/site-imagery/`. `assets/data/site-imagery.json` maps each page selector to its image, responsive sources, dimensions and descriptive alt text. Scenes are illustrative and do not establish company-facility, equipment or client claims. The homepage production caption identifies its illustrative scene. No generated workers, customer logos, machine models or certification marks were added.

`tools/site-imagery-generation.json` records the exact prompts, selected source files and built-in `image_gen__imagegen` mode. `tools/prepare_site_imagery.py` exports responsive WebPs from the preserved masters using Pillow; it does not generate or retouch artwork. `assets/css/site-imagery.css` keeps product collections fully visible with `contain`, while production/material photos fill their existing frames. It does not style the owner photograph, navigation or hero carousel.

After changing the mapping, apply the images without rebuilding other page content:

```powershell
python tools/site_imagery.py
```

The main authoring pipeline and focused company/enquiry updaters apply the same final imagery pass. Avoid running the full builder over independent direct HTML edits. The older fictional-face homepage scene and its edit notes remain archived but are no longer displayed.


### Homepage packaging banner (current)
The homepage banner uses six colour-printed concept versions of the original product compositions, with a scoped navy/amber/neutral design and larger, high-contrast text. Edit `tools/templates/home-hero.html` for the source markup, `assets/css/home-banner.css` for its layout and typography, and `assets/js/home-banner.js` for its automatic image crossfade. `tools/corporate_refresh.py` reads this template when generating the homepage. The first image and all content are usable without JavaScript. The slideshow has no manual controls, respects reduced motion and pauses outside the viewport or in a hidden tab.

Original plain PNGs and WebPs in `assets/media/hero-products/` and the first printed versions in `assets/media/hero-products/printed/` are preserved. The current, grounded printed versions live in `assets/media/hero-products/grounded/`, with generated transparent PNG masters and optimized 640px/1024px WebPs. Rear cartons sit lower in the compositions, gift-box lids rest on their boxes, and close contact shadows anchor the products to the existing round pedestal. Only the first image loads immediately; subsequent images load as needed. The former JS-created hero and overlapping feature strip have been replaced by static, accessible HTML. Contact and capability page edits made directly in HTML were preserved during this update; the full-site generator was not run.

The printed graphics are illustrative packaging concepts, not verified customer projects. The requested Pizza Hut print appears on the closed shallow pizza-box form in frame 6; the other frames use category-based retail, produce, tea, gift, bakery and industrial graphics. No Pizza Hut customer relationship is claimed. The first image alt text and screen-reader-only figure caption identify the conceptual imagery without adding visible carousel labels or controls. `tools/printed-packaging-generation.json` records the original print prompts and Pizza Hut print-style reference; `tools/grounded-packaging-generation.json` records the exact built-in grounding edit prompts, revisions and selected asset paths. The corrugated-wave background and five-second timing are preserved. Images crossfade in place for 1.2 seconds, with no zoom or vertical drift. The carousel JavaScript is unchanged.

The desktop hero now budgets its height against the viewport so the complete capability strip is visible on common laptop/desktop opening screens. Short windows use tighter spacing and proportionate heading sizes; very narrow screens retain a natural stacked layout. The strip uses a white surface, navy headings, slate descriptions, gold icons and neutral dividers, with its final colours in `assets/css/brand-theme.css`. It follows the same 1180px content grid as the header and hero text, with four desktop columns and two tablet/mobile columns. Its mobile layout has no negative overlap. Sizing rules live in `assets/css/home-theme.css`; the text, six-image carousel, product aspect ratios and navigation are unchanged.


### Homepage colour system
`assets/css/home-theme.css` provides homepage layout details. The shared `assets/css/brand-theme.css` sets white/light-grey reading surfaces, navy structure and gold accents. `assets/css/content-actions.css` refines the content sections before the navigation stylesheet loads. Colours: navy `#0F2A43`, amber `#D98A1F`, white and neutral `#F5F6F8`; body copy uses `#536372`. Large supporting panels are neutral, with gold on buttons and small details. The homepage closes with a white quality-marks row. The product images change automatically without visible captions. The hero's pale-grey curves and white pedestal now frame warm corrugated-cardboard waves with a fine orange edge, following the supplied background reference. `COLOUR-SYSTEM.md` records the earlier coverage audit and its method.


### Product display scene
The homepage product scene is styled in `assets/css/home-theme.css` and uses `assets/media/hero-products/corrugated-wave-background-1838.webp`, with 1200px and 800px responsive exports. This is a decorative generated studio background based on the user's supplied UI reference, not a company-facility photograph. The roughly 78KiB desktop WebP contains pale architectural curves, realistic kraft corrugated waves, a fine orange accent edge, the empty stone pedestal and its floor shadow. Products and all text remain separate HTML elements.

The desktop product stage uses a fixed contact plane within the pedestal's top surface. On mobile the existing background is reframed to centre the pedestal under the products, and their bottom anchor is aligned with the tabletop. Product images always use `object-fit: contain`; their source aspect ratios, automatic five-second schedule and 1.2-second opacity transitions are preserved. There is no product translation, scaling or bobbing during a fade. Reduced motion and inactive-tab behaviour remain supported. No visible captions or manual controls are added. Run `python tools/check_hero.py http://127.0.0.1:8765` against a local static server to verify responsive sizing, six-frame playback, fixed copy, stable transforms and accessibility fallbacks.

The new master is `assets/media/hero-products/corrugated-wave-background-master.png`; the built-in image-generation mode and exact prompt are recorded in `tools/corrugated-wave-background-notes.txt`. It was generated by editing only the previous navy background region. The original `reference-hero-background-*` assets, earlier studio images and SVGs are preserved. The navbar, hero wording, CTA markup, six product cutouts and other sections were preserved. Update both `tools/templates/home-hero.html` and `index.html` for local hero markup changes; avoid running the full-site generator over independent direct HTML edits.

### Shared company footer

The homepage closes with a compact white quality-marks row before the navy footer. The heading and an outlined documentation action sit above the full-width automatic logo rail. Fine neutral dividers align the section to the content grid. On mobile the action stacks below the heading. The earlier enquiry template remains preserved in `tools/templates/home-enquiry.html`; the final content-action pass omits its duplicate quotation prompt. Layout lives in `assets/css/home-theme.css` and `assets/css/content-actions.css`, with shared surface colours in `assets/css/brand-theme.css`. Contact numbers and email remain together in the compact footer. The original factory photograph is preserved.

All eight Techno Industries pages use `tools/templates/footer.html`. The compact navy footer groups the official logo, short company description and quotation button with company links, packaging categories, and verified phone/email/address details. The original black/blue logo is preserved on a light plate, with fine vertical column dividers. Colours are navy `#0F2A43`, neutral `#F5F6F8` and amber `#D98A1F`. The footer makes no unverified social, WhatsApp or opening-hour claims.

`assets/css/footer.css` loads after page styles and is scoped to `.site-footer`. Decorative carton watermarks come from the lightweight vector `assets/icons/footer-packaging-watermark.svg`; CSS positions mirrored copies at the outer edges with low opacity and no pointer interaction. Desktop columns become two columns on tablet, then stacked branding and contact details around two navigation columns on mobile. Mobile controls are at least 44px high. Footer links work without JavaScript; `main.js` keeps the current year up to date and tolerates the removed back-to-top control. Product category links use the catalogue's existing hash filtering. The independently branded Farm and Grand Techno pages retain their own footers.

The closing strip contains only the copyright and the user-requested credit, “Website developed by Nexora Digital Solutions”. The former bottom tagline, decorative symbol, Farm link and back-to-top button were removed. Copyright has no forced line break; both lines wrap naturally on narrow screens.

After editing the shared template, update only the footer without rebuilding any page bodies:

```powershell
python tools/sync_footer.py
python tools/sync_footer.py --check
python tools/check_footer.py http://127.0.0.1:5500
```

The full builder also reads this footer template. Footer QA checks all eight pages at seven widths, compact desktop height, updated credit/copyright, local links and category targets, mobile target sizes, keyboard focus and no-JavaScript navigation. It does not send messages or modify content.

### Quality and homepage marks animation

The four existing marks on `quality.html#quality-industry-marks` and `index.html#home-quality-marks` use a slow, seamless rightward loop. The homepage rail spans the content width beneath its fixed heading and documentation action; softly masked edges keep the moving logos contained. Each repeated group is wide enough to cover the viewport for a seamless loop. Logos stay upright and use `object-fit: contain`; captions and organization-logo wording retain their original meaning. `assets/css/quality-marks.css` controls the 64-second linear, transform-only animation and responsive groups; `assets/js/quality-marks.js` progressively enhances the original markup. These files load on the homepage and Quality page, including in the authoring generator.

The loop is fully automatic, with no manual controls or hover stops. Motion stops only while the section is off-screen or the tab is inactive. Reduced-motion users and visitors without JavaScript receive the original static grid with all four marks. Logos are prepared near the viewport before animation starts; the duplicate loop group is hidden from assistive technology and has no duplicate IDs or interactive elements. Original logo files, certification wording and the EDB/CEA organization-logo disclaimer are unchanged.

### Purposeful content actions

`tools/content_actions.py` is the final authoring pass for content links. Informational box structures, manufacturing strengths and quality checkpoints are static content. Repeated card-level enquiries and generic closing quotation bands are removed. Each homepage solution has one linked heading, and quality documentation has one shared contact action. Internal links use clear text labels without decorative arrow badges; the external Google Maps cue is retained.

The sticky quotation action, homepage product/quotation buttons, typed product-card enquiries, manufacturing consultation, useful section links, form controls, phone/email and directions remain available. Farm produce enquiries retain their `data-produce` selection behaviour. Grand Techno content and all shared navigation/footer markup are unchanged. The former blanket CSS rule that hid every text link was removed so useful actions, including contact-message copying, work correctly.

`assets/css/content-actions.css` styles the static information and closes gaps left by removed actions. It loads after the theme and before navigation. Product cards use two copy columns, and the contact map fills the row after its duplicate quote banner is removed. Company facts, all ten products and structures, eight sectors, original imagery and form options are preserved.

Apply only this pass after content edits, without rebuilding complete pages:

```powershell
python tools/sync_content_actions.py
python tools/sync_content_actions.py --check
python tools/check_content_actions.py http://127.0.0.1:8765
```

The optional Python authoring tools require BeautifulSoup (`pip install beautifulsoup4`); static hosting has no Python dependency. The main site builder also applies this pass. Verification checks content/form preservation, responsive layouts, product filtering and preselection, draft/copy behaviour, native disclosures and the no-JavaScript view. Tests prepare enquiries locally and do not send them.

### Coordinated content sections

Large gold fills were replaced with light-grey/white panels for the owner commitments, material advice, quality themes, document introduction and quotation guide. The homepage production-photo caption uses the same neutral finish. The About quality band keeps the real photograph under a navy overlay with white text. Gold remains a small accent.

The remaining manufacturing consultation uses a white bordered layout with a clearly visible factory-photo tile, navy copy and a navy action. On mobile the photo and full-width action stack naturally. Its earlier decorative carton illustration remains preserved but is hidden in this layout. These changes are scoped in `assets/css/brand-theme.css` and `assets/css/content-actions.css`; all content, photographs, navigation, forms and enquiry destinations are retained.

Run `python tools/check_section_design.py http://127.0.0.1:8765` to check responsive section layouts, text contrast, content preservation and the full-width logo loop, including reduced-motion and no-JavaScript views.

### Mobile homepage opening

The homepage rules in `assets/css/mobile-responsive.css` apply only at widths up to 768px. The order is label, 34–42px heading, description, two full-width actions, product scene and existing assurance. The original studio backdrop bleeds to the screen edges and blends into the light hero background; the six transparent WebPs stay sharp and contained. Reserved stage and heading dimensions prevent image and font changes from shifting the content. No new images, dependencies or carousel controls are added. The features use two columns, with one column at 340px and below for comfortable wrapping.

The mobile header uses a larger logo and a 44px menu control across all pages. `assets/js/navigation.js` moves focus into its opened drawer and closes it when keyboard focus leaves the header; these refinements apply at 768px and below. Existing dropdown, Escape, outside-click and link-close behavior is retained. Desktop geometry, all company text, image assets, links and the carousel's five-second interval/1.2-second crossfade are preserved. Generic compact typography rules exclude the homepage hero so its mobile design does not require competing `!important` overrides.

### Mobile layouts across the website

At 320–768px, product catalogue cards, manufacturing cards, homepage solution photographs and Farm produce cards use two columns with proportional images and complete text. Product category buttons remain a single horizontally scrollable row with 44px touch targets. Illustrated packaging uses `contain`; factory photographs use `cover`. The grid images in `index.html`, `products.html` and `capabilities.html` declare half-width mobile `sizes` hints to avoid fetching unnecessarily large source files on phones. The desktop hints are retained.

`mobile-responsive.css` also provides consistent reading sizes, 16px form fields with 48px control heights, space for the Contact form's icons, and a natural aspect ratio for the About inset photograph. Text-heavy sections and forms remain stacked where needed. Farm card actions align at the bottom, and the Quality marks keep their automatic rightward loop while showing two marks across on phones. `footer.css` keeps the mobile directory readable with 44px links. All changes are inside the 768px breakpoint; desktop layouts and original assets are unchanged.

### Verified company map

The Contact map uses the Google-provided business embed for **Techno Industries Ltd**, the listing for Techno Printpack. Verified on 30 November 2026: its website, telephone and 227/1 Ghanarathana Mawatha address match the company's official details. The pin is `6.7114041, 80.0157174`; the Google listing CID is `13770057750204548157`. This replaces the former address search that resolved to the Raigama area.

`assets/data/company-profile.json` stores the verified listing URL, embed and coordinate-based directions URL under `contact.map`. The Contact authoring template reads those values through `tools/simple_enquiries.py`. To apply only a future verified map correction without rebuilding Contact or Enquiry content, run `python tools/sync_company_location.py`. Written contact/footer addresses remain the official published address.
