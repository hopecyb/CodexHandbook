"""Rebuild the fictional handoff sheets in a NEW directory. No OCR or network."""
import argparse
import io
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

W, H = 420, 400
INK, MUTED, GREEN, LINE, PAPER = '#172F2D', '#445C59', '#216C61', '#BECFC9', '#FAFBF8'
MARGIN = 30


def scan_strip(font_file):
    # Simulate ink loss directly in pixels. No count is supplied, even here.
    image = Image.new('RGB', (740, 104), (240, 237, 228))
    draw = ImageDraw.Draw(image)
    face = ImageFont.truetype(str(font_file), 43)
    x, y = 28, 18
    prefix = '签收记录留存'
    draw.text((x, y), prefix, font=face, fill='#393935', anchor='lt')
    edge = round(x + draw.textlength(prefix, font=face))
    draw.text((edge + 48, y), '份。', font=face, fill='#393935', anchor='lt')
    rng = random.Random(345)
    for i in range(edge, edge + 48, 3):
        for j in range(y - 2, y + 47, 3):
            gray = rng.randint(92, 201)
            draw.rectangle((i, j, i + 2, j + 2), fill=(gray, gray, gray))
    for _ in range(850):
        x, y = rng.randrange(740), rng.randrange(104)
        if image.getpixel((x, y)) == (240, 237, 228):
            gray = rng.randint(201, 232)
            draw.point((x, y), fill=(gray, gray, gray))
    stream = io.BytesIO()
    image.save(stream, 'PNG')
    return ImageReader(io.BytesIO(stream.getvalue()))


def text(c, x, y, size, s, color=INK):
    c.setFillColor(HexColor(color))
    c.setFont('CardText', size)
    c.drawString(x, y, s)


def rule(c, y):
    c.setStrokeColor(HexColor(LINE))
    c.setLineWidth(.6)
    c.line(MARGIN, y, W - MARGIN, y)


def sheet(c, rev, page, clauses, strip):
    c.setFillColor(HexColor(PAPER))
    c.rect(0, 0, W, H, stroke=0, fill=1)
    text(c, MARGIN, H - 29, 9, '桥西小展  /  现场工作单', GREEN)
    text(c, 310, H - 29, 9, f'清样  {rev}     内部用', GREEN)
    text(c, MARGIN, H - 77, 27, '展品交接须知')
    text(c, MARGIN, H - 102, 10, '交给布展志愿者，收件时随箱核对。', MUTED)
    rule(c, H - 122)
    for index, (number, title, body) in enumerate(clauses):
        top = H - 154 - index * 100
        text(c, MARGIN, top, 13, f'第{number}条   {title}', GREEN)
        if body is None:
            c.drawImage(strip, MARGIN, top - 48, width=275, height=38.65)
        else:
            text(c, MARGIN, top - 35, 16, body)
    rule(c, 43)
    text(c, MARGIN, 24, 9, '虚构教学样本  /  非实际活动通知', MUTED)
    text(c, 346, 24, 9, f'{page}  /  2', MUTED)
    c.showPage()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--font', required=True, type=Path, help='Noto Sans SC Regular (TrueType)')
    parser.add_argument('new_directory', type=Path)
    args = parser.parse_args()
    pdfmetrics.registerFont(TTFont('CardText', str(args.font)))
    strip = scan_strip(args.font)
    args.new_directory.mkdir(parents=True, exist_ok=False)
    box = ('二', '箱签', '外箱右上角标注展品编号。')
    for rev, name, day in [('A', 'old', 8), ('B', 'new', 10)]:
        date = ('一', '送件', f'送件截止为 12 月 {day} 日 16:00。')
        keep = ('三', '签收', '签收记录留存两份。' if rev == 'A' else None)
        pages = [[date, box], [keep]] if rev == 'A' else [[date], [box, keep]]
        c = canvas.Canvas(str(args.new_directory / f'{name}.pdf'), pagesize=(W, H), invariant=1)
        c.setTitle(f'展品交接须知 - 清样 {rev}')
        c.setAuthor('Codex Handbook')
        for page, items in enumerate(pages, 1):
            sheet(c, rev, page, items, strip)
        c.save()


if __name__ == '__main__':
    main()
