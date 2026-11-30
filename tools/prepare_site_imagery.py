"""Export selected generated photographs without altering original company assets."""
import json
from pathlib import Path
import shutil
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'tools/site-imagery-generation.json'
OUTPUT = ROOT / 'assets/media/site-imagery'
ALT = {
    'corrugated-materials': 'Illustrative close-up of layered corrugated board and visible flute profiles',
    'packaging-production': 'Illustrative corrugated carton production workbench with board sheets and converting equipment',
    'printed-diecut-packaging': 'Illustrative printed mailer, retail carton and handled box with navy and amber graphics',
    'specialty-packaging': 'Illustrative handmade, gift, clear PVC and wooden packaging formats',
    'printing-process': 'Illustrative packaging printing rollers guiding a navy and amber carton blank',
    'custom-structures': 'Illustrative partitioned carton, die-cut blank and self-locking corrugated mailer',
    'quality-inspection': 'Illustrative corrugated board and carton inspection workbench with ruler and square',
}


def export_images():
    generation = json.loads(MANIFEST.read_text(encoding='utf-8'))
    OUTPUT.mkdir(parents=True, exist_ok=True)
    images = {}
    for item in generation['items']:
        key = item['key']
        sidecar = ROOT / f'tmp/site-imagery-20261130/generated-{key}.json'
        if sidecar.exists():
            item.update(json.loads(sidecar.read_text(encoding='utf-8')))
        source = Path(item['generatedPath'])
        master = OUTPUT / f'{key}-master.png'
        if source.is_file() and source.resolve() != master.resolve():
            shutil.copy2(source, master)
        assert master.is_file(), f'Missing selected master for {key}'
        with Image.open(master) as source_image:
            source_image = source_image.convert('RGB')
            width, height = source_image.size
            assert width >= 1500 and height >= 900, source_image.size
            variants = []
            for target_width in (640, 960, width):
                target_height = round(target_width * height / width)
                target = OUTPUT / f'{key}-{target_width}.webp'
                source_image.resize((target_width, target_height), Image.Resampling.LANCZOS).save(target, 'WEBP', quality=88, method=6)
                variants.append((target.relative_to(ROOT).as_posix(), target_width))
        item['master'] = master.relative_to(ROOT).as_posix()
        item['exportWidths'] = [size for _, size in variants]
        images[key] = {
            'master': item['master'], 'src': variants[-1][0],
            'srcset': ', '.join(f'{path} {size}w' for path, size in variants),
            'width': width, 'height': height, 'alt': ALT[key],
            'provenance': 'Generated illustrative photography; not evidence of a specific company facility or equipment.',
        }
    catalogue = json.loads((ROOT / 'assets/data/catalogue-images.json').read_text(encoding='utf-8'))
    images['corrugated-products'] = catalogue['images']['Value-Added Corrugated Boxes']
    images['die-cut-products'] = catalogue['images']['Die-Cut Corrugated Boxes']
    mapping = {
        'index': [
            ('.corp-about-photo img', 'packaging-production', 'editorial'),
            ('.corp-solutions article:nth-child(1) img', 'corrugated-products', 'product'),
            ('.corp-solutions article:nth-child(2) img', 'printed-diecut-packaging', 'product'),
            ('.corp-solutions article:nth-child(3) img', 'specialty-packaging', 'product'),
        ],
        'about': [
            ('.about-hero-photo img', 'packaging-production', 'hero'),
            ('.about-main-photo img', 'packaging-production', 'editorial'),
            ('.about-detail-photo img', 'corrugated-materials', 'detail'),
            ('.company-services-photo img', 'printing-process', 'editorial'),
            ('.about-approach-photo img', 'printing-process', 'hero'),
        ],
        'products': [('.catalogue-hero-photo img', 'corrugated-materials', 'hero')],
        'capabilities': [
            ('.capabilities-hero-photo img', 'packaging-production', 'hero'),
            ('#printing .capability-card-photo img', 'printing-process', 'process'),
            ('#die-cutting .capability-card-photo img', 'die-cut-products', 'product'),
            ('#custom-structures .capability-card-photo img', 'custom-structures', 'product'),
            ('#finishing .capability-card-photo img', 'printed-diecut-packaging', 'product'),
            ('.capability-cta-photo img', 'corrugated-materials', 'hero'),
        ],
        'industries': [('.internal-hero .hero-image img', 'specialty-packaging', 'hero')],
        'quality': [
            ('.quality-hero .capabilities-hero-photo img', 'quality-inspection', 'hero'),
            ('.quality-photo-frame img', 'quality-inspection', 'editorial'),
        ],
        'contact': [('.enquiry-hero-photo', 'printed-diecut-packaging', 'hero')],
        'quotation': [('.enquiry-hero-photo', 'printed-diecut-packaging', 'hero')],
    }
    data = {
        'kind': 'Generated illustrative packaging photography',
        'note': 'Generated scenes illustrate packaging materials, formats and processes. They do not depict the company premises or establish equipment, certification or customer claims.',
        'images': images,
        'pages': {page: [{'selector': selector, 'image': key, 'presentation': kind} for selector, key, kind in rows] for page, rows in mapping.items()},
        'social_image': images['printed-diecut-packaging']['src'],
    }
    MANIFEST.write_text(json.dumps(generation, indent=2) + '\n', encoding='utf-8')
    (ROOT / 'assets/data/site-imagery.json').write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')
    webps = list(OUTPUT.glob('*.webp'))
    print(f'Exported {len(images) - 2} new masters, {len(webps)} WebPs, {sum(p.stat().st_size for p in webps):,} bytes total.')


if __name__ == '__main__':
    export_images()
