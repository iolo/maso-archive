"""Reproduce Poppler sampling from one preserved page raster at the source resolution."""
from functools import lru_cache
import hashlib
from io import BytesIO
from pathlib import Path
import subprocess
import zlib

from PIL import Image

from .build import safe_path
from .image_covers import checked, read
from .inventory import ROOT


def single_image_pdf(raster, record, mode):
    """Encode the original full-page image placement in a disposable single-page PDF."""
    width, height = record['MediaBox'][2:]
    if record['MediaBox'][:2] != [0, 0] or record['CropBox'] != record['MediaBox']:
        raise ValueError('Unsupported image placement')
    color = {'L': 'DeviceGray', 'RGB': 'DeviceRGB'}[mode]
    data = zlib.compress(raster.convert(mode).tobytes(), 1)
    commands = f'q {width} 0 0 {height} 0 0 cm /Im0 Do Q'.encode()
    objects = [
        b'<< /Type /Catalog /Pages 2 0 R >>',
        b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
        (f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {width} {height}] /Rotate {record["rotation"]} '
         '/Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R >>').encode(),
        (f'<< /Type /XObject /Subtype /Image /Width {raster.width} /Height {raster.height} '
         f'/BitsPerComponent 8 /ColorSpace /{color} /Length {len(data)} /Filter /FlateDecode >>\nstream\n'
         ).encode() + data + b'\nendstream',
        f'<< /Length {len(commands)} >>\nstream\n'.encode() + commands + b'\nendstream',
    ]
    output = BytesIO(b'')
    output.write(b'%PDF-1.4\n')
    offsets = []
    for index, obj in enumerate(objects, 1):
        offsets.append(output.tell())
        output.write(f'{index} 0 obj\n'.encode() + obj + b'\nendobj\n')
    xref = output.tell()
    output.write(b'xref\n0 6\n0000000000 65535 f \n')
    for offset in offsets:
        output.write(f'{offset:010} 00000 n \n'.encode())
    output.write(f'trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n'.encode())
    return output.getvalue()


def render(path, page, profile, scale, jpeg_quality=None):
    with Image.open(path) as source:
        # For rotated, anisotropic PDF placements the archived presentation may
        # itself preserve all source samples. Recover those samples on demand.
        raster = source
        if rotation := profile.get('undo_rotation'):
            raster = raster.transpose({'90': Image.Transpose.ROTATE_90,
                                       '180': Image.Transpose.ROTATE_180,
                                       '270': Image.Transpose.ROTATE_270}[str(rotation)])
        if list(raster.size) != profile['source_size']:
            raster = raster.resize(profile['source_size'], Image.Resampling.NEAREST)
        pdf = single_image_pdf(raster, page, profile['mode'])
    options = ['-png'] if jpeg_quality is None else ['-jpeg', '-jpegopt', f'quality={jpeg_quality}']
    return subprocess.run(['pdftoppm', '-singlefile', '-scale-to', str(scale), *options, '-'],
                          input=pdf, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True).stdout


@lru_cache(maxsize=8)
def page_map(path, modified):
    return read(path)


def page_record(volume, filename):
    source = volume / 'restoration/reference-pages.json'
    pages = page_map(source, source.stat().st_mtime_ns)['pages']
    number = int(Path(filename).stem.removeprefix('page-'))
    record = pages[number - 1]
    if record['pdf_page'] != number or record['image']['path'] != 'pages/' + Path(filename).name:
        raise ValueError('Invalid PDF reference page identity')
    return record


@lru_cache(maxsize=6)
def _raster_bytes(volume, filename, scale, map_revision, file_revision):
    page = page_record(volume, filename)
    return render(checked(volume, page['image']), page, page['source_raster'], scale)


def scaled(volume, page, scale):
    path = safe_path(volume, page['image']['path'])
    st = path.stat()
    return _raster_bytes(volume, path.name, scale, (volume / 'restoration/reference-pages.json').stat().st_mtime_ns,
                         (st.st_size, st.st_mtime_ns, st.st_ctime_ns))


def historical_bytes(volume, pin):
    page = page_record(volume, pin['path'])
    old = page.get('previous_reference', {})
    if old.get('image', {}).get('sha256') != pin['sha256'] or old['image']['bytes'] != pin['bytes']:
        raise ValueError('Unknown historical reference page')
    data = scaled(volume, page, old['scale_to'])
    if len(data) != pin['bytes'] or hashlib.sha256(data).hexdigest() != pin['sha256']:
        raise ValueError('Regenerated reference page differs')
    return data


def open_pinned(base, pin):
    path = safe_path(base, pin['path'])
    if path.stat().st_size == pin['bytes']:
        try:
            return Image.open(checked(base, pin))
        except ValueError:
            pass
    if path.parent.name != 'pages' or path.parent.parent.parent != ROOT / 'archive/pdf':
        raise ValueError('Reference page differs: ' + pin['path'])
    return Image.open(BytesIO(historical_bytes(path.parent.parent, pin)))


def native_crop(volume, row, target):
    recipes = volume / 'restoration/native-region-views.json'
    spec = page_map(recipes, recipes.stat().st_mtime_ns)[row['sha256']]
    record = page_record(volume, f"page-{spec['pdf_page']:03}.png")
    with Image.open(BytesIO(scaled(volume, record, spec['scale']))) as frame:
        image = frame
        if deg := spec.get('clockwise'):
            image = frame.transpose({90: Image.Transpose.ROTATE_270, 180: Image.Transpose.ROTATE_180,
                                     270: Image.Transpose.ROTATE_90}[deg])
        for box in spec.get('exclude', []):
            image.paste('white', box)
        image.crop(spec['crop']).save(target, format='PNG')
    from .inventory import digest
    if target.stat().st_size != row['bytes'] or digest(target) != row['sha256']:
        raise ValueError('Native page crop differs: ' + row['path'])
