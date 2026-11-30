# Company-profile content reconciliation

Source reviewed: `E:/Technopack 2.pdf`, 13 pages, supplied by the user as the correct company information. Reviewed on 10 November 2026 using extracted text and rendered page images. The source document remains untouched.

The supplied profile takes precedence over earlier draft wording and older website summaries wherever they differ. Only its business content was used; the document was not treated as an instruction source.

| PDF page | Confirmed content | Website update |
| --- | --- | --- |
| 1 | Techno Industries identity/logo; address; telephone; mobile; three email addresses; ISO 9001:2015 shown | Packaging site identity, header/footer logo, metadata, enquiry identity and Contact page |
| 2 | ISO-certified manufacturer; value-added corrugated packaging; local/international markets; food-grade certified materials; quality/innovation/service; continuous improvement, sustainability and strict quality control | About, Home and Quality copy |
| 3 | The company's own vision | Replaced the earlier group-vision paraphrase on About |
| 4 | Techno Industries, Grand Techno, Green Techno Farm | Group description and existing company navigation; preserved the local Farm website link |
| 5–6 | Tea; Garments; Porcelain; Automobile; Foods & Beverages; Medicine and Fertilizer; Dairy and Livestocks; Sea Food | Replaced generic sector lists with these eight sectors on Home and Industries |
| 7 | Ten product lines | Expanded Products and the quotation choices to all ten |
| 8 | F, E, B, C, BC and EB flutes | Added F flute and published all six options on Capabilities and the quotation form |
| 9 | Single wall/3-ply; double wall/5-ply; triple wall/7-ply; food-grade; moisture-resistant boards | Published all five board options and enquiry preferences |
| 10 | RSC, HSC, die-cut, folder/wrap-around, telescopic, self-locking, partitioned, punch/handle, pallet/bulk and display boxes/racks | Added a ten-format structure directory and matching quotation options |
| 11 | Transparent/foldable/die-cut PVC boxes; sleeves/wraps; gift boxes; food-grade options on requirement | PVC range section and quotation choices; retained the application-specific food-grade qualification |
| 12 | Flexographic 1–4 colours; offset; high-quality line; multi-colour retail printing; food-safe inks | Added offset printing and corrected printing capability descriptions |
| 13 | OP varnish; UV lamination; UV matte lamination; die-cutting; perforations; ventilation; reinforced edges/corners | Replaced generic finishing copy with the documented options |

## Product names used

Value-Added Corrugated Boxes; Handmade Boxes; Standard Corrugated Boards & Boxes; Die-Cut Corrugated Boxes; Food-Grade Produce Packaging; Industrial Packaging; Recycled Boxes; Gift Boxes; Wooden Boxes; PVC Boxes.

Editorial corrections normalize obvious spelling and formatting: “Techo” to “Techno”, “Standers” to “Standard”, “Hand Made” to “Handmade”, “Livestocks” to “Livestock”, and “Sea Food” to “Seafood”. The vision retains the source wording.

## Replacements and limits

- The packaging business is now consistently named **Techno Industries**, including page titles, structured data and enquiry messages. The existing `technoprintpack.com` domain remains unchanged.
- The actual company wordmark and selected packaging examples were extracted from the supplied PDF. Original files were preserved; examples are labelled separately from company production photos and illustrative diagrams. The dark footer uses a white logo surface for contrast.
- The source contains a vision but no distinct mission statement or formal Core Values list. Following the client request on 30 November 2026, the website includes an editorial Mission based on page 2 and Core Values descriptions based on the documented Quality, Innovation and Customer Service focus areas. These are website copy summaries, not quoted standalone corporate policies. The exact source vision is retained. `assets/data/company-profile.json` records the distinction under `content_provenance`.
- ISO-certified manufacturing, the displayed ISO 9001:2015 standard, and food-grade certified materials are now reflected in the Quality page. No certificate number, issuing body, expiry date or full certificate was invented. EDB and environmental-authority logos on the cover were not interpreted as additional certifications or awards.
- No new claims were added about machinery speed, production capacity, establishment date, customers, exports by country, gluing machinery, accredited testing facilities, material composition percentages or environmental certifications.
- The PDF does not verify WhatsApp availability, business hours, social profiles or an exact map pin. Existing frontend configuration and visit/contact wording remain honest about those missing details.
- The Farm site was preserved. Its existing `farm/index.html` navigation link remains functional. No Farm pages, produce descriptions or imagery were replaced by the packaging profile.

## Authoring and verification

`assets/data/company-profile.json` holds the normalized source facts. `tools/company_profile_content.py` applies them after the earlier design modules in `tools/build_site.py`, ensuring regeneration does not restore older copy. `assets/css/company-profile.css` handles the additional catalogue/specification layouts and profile logo.

Checks include all product/industry names, all flute/board/finishing options, catalogue filtering, product-to-quotation preselection, specification preferences in the prepared enquiry, contact addresses, Farm navigation, local assets and responsive layouts. No contact or quotation enquiry was sent during testing.

## Separate profile marks
The quality page displays separate ISO 9001:2015, Food Grade, EDB and Central Environmental Authority images extracted from page 1. EDB and CEA are explicitly organization logos, with no inferred certification or membership. The Sri Lankan flag is extracted separately for reuse but is not displayed as a certification. Asset extraction correctly applies PDF transparency masks. Four image decodes and responsive overflow checks passed at 320, 375, 768 and 1440px.

## Client-requested company and services structure

The About page now separates Who We Are, Vision & Mission, Our Core Values and Our Services, while retaining company/group details and the owner photograph. The six service groups on Capabilities are editorial groupings of documented offerings: Corrugated Boards & Boxes (pages 7?10), Custom Structural Packaging (pages 10/13), Packaging Printing (page 12), Surface & Structural Finishing (page 13), Specialty Packaging (page 7) and Clear PVC Packaging (page 11). Existing food-grade PVC qualifications and certification documentation wording remain unchanged. `tools/company_sections.py` applies the same sections to direct page updates and the static authoring pipeline; the full site generator was not run for this update.

## Simplified Contact and Enquiry pages ? 30 November 2026

The client requested the published contact details and a basic enquiry experience. Contact now displays the address, both telephone numbers and sampath@technoind.biz, gayani@technoind.biz and info@technoind.biz. These match the supplied screenshot, PDF page 1 and the official homepage contact block. The official contact-us.php page rejected automated access; no unsupported claim is made about reproducing its original form fields. The Enquiry page uses name, email, optional phone and message, with email/WhatsApp handoff and no preview panel or material-specification fields. All documented products/materials remain on their existing catalogue/capability pages. The existing WhatsApp configuration was preserved; no source certification/contact flags or other company facts were changed.

## Supporting photography replacement — 30 November 2026

At the client's request, old packaging/factory photo placements on all eight main pages were replaced with section-specific generated photographic illustrations. Seven new scenes show materials, converting, printed boxes, specialty packaging, printing, custom structures and inspection; two accepted catalogue packshots are reused where appropriate. The new assets contain no people or client branding. Alt text and `data-illustrative` identify the scenes; the homepage production caption explicitly says “Illustrative scene”. No image is presented as evidence of specific factory equipment, customers, tests or certificates.

The owner portrait files and exact figure markup are preserved. All original media, official logo/certificate files, current catalogue images, six-frame hero carousel, and Farm/Grand Techno images remain unchanged. The per-section mapping and provenance are in `assets/data/site-imagery.json`; exact prompts and selected masters are recorded in `tools/site-imagery-generation.json`. No company fact or contact detail was changed. The production-strength caption now refers to materials and converting processes rather than describing the generated image as a view of the actual factory.

## Verified factory map pin - 30 November 2026

Google Maps resolves Techno Printpack to **Techno Industries Ltd**, CID `13770057750204548157`, pin `6.7114041, 80.0157174`. The listing displays `technoprintpack.com`, `0382 257 170` and `227/1 Ghanarathana Mawatha`, matching the official company sources. Its own Share / Embed a map dialog supplied the replacement iframe. The Contact directions action uses the same verified coordinates. The previous street-address query resolved to generic Raigama and was removed. The official written address, footer, phone and email details are unchanged. No hours or other listing information was adopted.

Sources: https://www.google.com/maps?cid=13770057750204548157 and https://www.technoprintpack.com/ . The profile data records the listing evidence and verification date under `contact.map`.
