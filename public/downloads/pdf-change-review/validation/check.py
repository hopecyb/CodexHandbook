"""Check the fixed exercise inputs, not a reader's conclusions."""
import hashlib
from pathlib import Path

import pdfplumber

root = Path(__file__).resolve().parents[1]
rules = {
    'old': [
        ['送件截止为 12 月 8 日 16:00。', '外箱右上角标注展品编号。'],
        ['签收记录留存两份。'],
    ],
    'new': [
        ['送件截止为 12 月 10 日 16:00。'],
        ['外箱右上角标注展品编号。', '第三条 签收'],
    ],
}
for name, expected in rules.items():
    pdf = root / 'input' / f'{name}.pdf'
    print(pdf.name, hashlib.sha256(pdf.read_bytes()).hexdigest())
    with pdfplumber.open(pdf) as doc:
        assert len(doc.pages) == 2
        pages = [p.extract_text() or '' for p in doc.pages]
        for i, phrases in enumerate(expected):
            for phrase in phrases:
                assert phrase in pages[i] and phrase not in pages[1-i], (name, i + 1, phrase)
        for i, p in enumerate(doc.pages):
            print(f'p{i+1}: {len(expected[i])} anchor(s); {len(p.images)} image(s)')
        if name == 'new':
            assert '签收记录留存' not in ''.join(pages) and '份' not in ''.join(pages)
            p = doc.pages[1]
            assert len(p.images) == 1
            img = p.images[0]
            bounds = (img['x0'], img['top'], img['x1'], img['bottom'])
            assert not p.crop(bounds).chars, 'Unexpected text over the scanned strip'
print('PASS: anchors, page move and image-only strip. Read the pixels separately.')
