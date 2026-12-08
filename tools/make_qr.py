"""Make QR codes for the study site home page and EN/JA Microsoft Forms.

Needs: python3 -m pip install segno
"""
from pathlib import Path
import re
import segno

IMAGES = Path(__file__).resolve().parent.parent / 'images'

EN_PREFILL_BASE = (
    'https://forms.cloud.microsoft/Pages/ResponsePage.aspx'
    '?id=g7JUf-0iPEqpRHX3VeWDBlnVIY7qdBhEm0oWhRsB39BUMUlOMkNIN1BDMU9MTjY1UFRJMkZGRVlCSS4u'
    '&r1edd52252cb349fc91286d1984bd028e=%22{order}%22'
)

JA_PREFILL_BASE = (
    'https://forms.cloud.microsoft/Pages/ResponsePage.aspx'
    '?id=g7JUf-0iPEqpRHX3VeWDBlnVIY7qdBhEm0oWhRsB39BUOURTTllVWVNSTkxOTFdUT0I0UURZTExEWC4u'
    '&r46b20c569e8b424e8b782e6459de5a3e=%22{order}%22'
)

TARGETS = [
    ('qr-home.svg', 'https://cbct-2026.github.io/wisdom-tooth/'),
    ('qr-form-en.svg', 'https://forms.cloud.microsoft/r/YUmReSXhMz'),
    ('qr-form-ja.svg', 'https://forms.cloud.microsoft/r/aGP35Gsv1u'),
] + [
    (f'qr-form-en-{order}.svg', EN_PREFILL_BASE.format(order=order))
    for order in ('ABDC', 'BCAD', 'CDBA', 'DACB')
] + [
    (f'qr-form-ja-{order}.svg', JA_PREFILL_BASE.format(order=order))
    for order in ('ABDC', 'BCAD', 'CDBA', 'DACB')
]

for filename, url in TARGETS:
    out = IMAGES / filename
    qr = segno.make(url, error='m')
    qr.save(out, scale=10, border=4, dark='#000000', light='#ffffff', xmldecl=False,
            svgns=True, title='QR code: ' + url)
    # Add a viewBox so the image scales cleanly to any size (full screen view).
    svg = out.read_text()
    size = re.search(r'width="(\d+)"', svg).group(1)
    out.write_text(svg.replace('<svg ', f'<svg viewBox="0 0 {size} {size}" ', 1))
    print(out, qr.version, qr.error)

