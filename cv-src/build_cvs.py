"""Build both one-page CVs with Python 3, ReportLab 4 and Liberation fonts.

From the repository root run: python cv-src/build_cvs.py
Use --font-dir to point to the Liberation .ttf files on another system.
"""

import argparse
import os
from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

import automation
import it_operations

MARGIN = 45
PAPER_WIDTH, PAPER_HEIGHT = A4
CONTENT_WIDTH = PAPER_WIDTH - 2 * MARGIN
GREEN = '#165748'
INK = '#19372F'
OUTPUT_DIR = Path(__file__).resolve().parents[1] / 'cv'


def register_fonts(font_dir):
    if font_dir is None:
        font_roots = (Path('/usr/share/fonts/truetype/liberation'), Path('/usr/share/fonts/truetype/liberation2'))
        font_dir = next((root for root in font_roots if (root / 'LiberationSans-Regular.ttf').is_file()), None)
    if font_dir is None:
        raise SystemExit('Supply --font-dir with the path to the Liberation TrueType fonts.')
    for name, filename in (
        ('PortfolioSans', 'LiberationSans-Regular.ttf'),
        ('PortfolioBold', 'LiberationSans-Bold.ttf'),
        ('PortfolioSerif', 'LiberationSerif-Regular.ttf'),
    ):
        pdfmetrics.registerFont(TTFont(name, str(font_dir / filename)))
    pdfmetrics.registerFontFamily('PortfolioSans', normal='PortfolioSans', bold='PortfolioBold')
    pdfmetrics.registerFontFamily('PortfolioBold', normal='PortfolioBold', bold='PortfolioBold')


class CVPage:
    def __init__(self, output, role, section_spacing):
        self.canvas = Canvas(output, pagesize=A4, pageCompression=1, invariant=1, lang='en')
        self.canvas.setTitle('Rehman Nadeem | ' + role)
        self.canvas.setSubject(role)
        self.canvas.setAuthor('Rehman Nadeem')
        self.canvas.setCreator('Rehman Nadeem portfolio')
        self.section_spacing = section_spacing
        self.top = PAPER_HEIGHT - 37
        self.canvas.setFillColor(colors.HexColor(GREEN))
        self.canvas.rect(MARGIN, self.top, 42, 3.4, stroke=0, fill=1)
        self.top -= 9
        self.paragraph('Rehman Nadeem', font='PortfolioSerif', size=37, leading=39, after=2)
        self.paragraph(role, font='PortfolioBold', size=15.2, leading=18, color=GREEN, after=6)
        self.paragraph(
            'Lahore, Pakistan (UTC+5)  |  Remote across time zones  |  Open to Gulf relocation',
            size=10.1, leading=13, color='#3D5148', after=2
        )
        contacts = (
            self.link('nadeem@armans.ai', 'mailto:nadeem@armans.ai'),
            self.link('rehmannadeem.github.io', 'https://rehmannadeem.github.io/'),
            self.link('LinkedIn', 'https://www.linkedin.com/in/rehman-nadeem-1b4002390/'),
            self.link('GitHub', 'https://github.com/rehmannadeem'),
        )
        self.paragraph(' &nbsp;|&nbsp; '.join(contacts), size=10.1, leading=13, after=2)

    @staticmethod
    def link(label, url):
        return f'<a href={quoteattr(url)} color="{GREEN}"><u>{escape(label)}</u></a>'

    def paragraph(self, text, *, font='PortfolioSans', size=10.9, leading=13.5, after=3.5, color=INK, bullet=False):
        style = ParagraphStyle(
            'copy', fontName=font, fontSize=size, leading=leading, textColor=colors.HexColor(color),
            leftIndent=12 if bullet else 0, bulletIndent=1, bulletFontName='PortfolioSans', bulletFontSize=9
        )
        paragraph = Paragraph(text, style, bulletText='•' if bullet else None)
        _, height = paragraph.wrap(CONTENT_WIDTH, PAPER_HEIGHT)
        self.top -= height
        paragraph.drawOn(self.canvas, MARGIN, self.top)
        self.top -= after

    def section(self, title):
        self.top -= self.section_spacing
        self.canvas.setStrokeColor(colors.HexColor('#C5D2C7'))
        self.canvas.setLineWidth(0.6)
        self.canvas.line(MARGIN, self.top, PAPER_WIDTH - MARGIN, self.top)
        self.top -= 6
        self.paragraph(title, font='PortfolioBold', size=11.4, leading=14, color=GREEN, after=5)

    def item(self, title, description):
        self.paragraph(title, font='PortfolioBold', size=10.9, leading=14, after=1.6)
        self.paragraph(description, after=5)

    def education(self, degree):
        self.section('Education and certification')
        self.paragraph(escape(degree) + ' &nbsp;|&nbsp; B.Com, University of the Punjab', after=1.4)
        self.paragraph('Microsoft Certified Professional (2002, historical). IBM Tools for Data Science (2025).', after=0)

    def finish(self):
        if self.top < 30:
            raise ValueError('The CV exceeds one A4 page. Shorten the copy or adjust its spacing.')
        self.canvas.showPage()
        self.canvas.save()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--font-dir', type=Path, help='Directory containing the Liberation TrueType fonts')
    args = parser.parse_args()
    register_fonts(args.font_dir)
    # Preserve the revision date in deterministic exports unless a later build specifies its own.
    os.environ.setdefault('SOURCE_DATE_EPOCH', '1795996800')
    rendered = {}
    for source in (it_operations, automation):
        output = BytesIO()
        page = CVPage(output, source.TITLE, source.SECTION_SPACING)
        source.write(page)
        page.finish()
        rendered[source.FILENAME] = output.getvalue()

    OUTPUT_DIR.mkdir(exist_ok=True)
    for filename, data in rendered.items():
        (OUTPUT_DIR / filename).write_bytes(data)


if __name__ == '__main__':
    main()
