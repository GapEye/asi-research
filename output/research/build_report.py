from pathlib import Path
import re
from html import escape

from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Preformatted, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'output/research/rsi-capabilities-analysis.md'
OUTPUT = ROOT / 'output/pdf/rsi-capabilities-analysis.pdf'
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

for name, file in [('Arial', 'arial.ttf'), ('Arial-Bold', 'arialbd.ttf'), ('Arial-Italic', 'ariali.ttf'), ('Arial-BoldItalic', 'arialbi.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(Path(r'C:\Windows\Fonts') / file)))
pdfmetrics.registerFontFamily('Arial', normal='Arial', bold='Arial-Bold', italic='Arial-Italic', boldItalic='Arial-BoldItalic')

styles = {
    'body': ParagraphStyle('Body', fontName='Arial', fontSize=10.1, leading=14.1, spaceAfter=7.4, allowWidows=0, allowOrphans=0),
    'title': ParagraphStyle('Title', fontName='Arial-Bold', fontSize=22, leading=26, spaceAfter=17, keepWithNext=True),
    'h2': ParagraphStyle('H2', fontName='Arial-Bold', fontSize=15, leading=19, spaceBefore=13, spaceAfter=9, keepWithNext=True),
    'h3': ParagraphStyle('H3', fontName='Arial-Bold', fontSize=11.8, leading=15.2, spaceBefore=9, spaceAfter=7, keepWithNext=True),
    'table': ParagraphStyle('Table', fontName='Arial', fontSize=8.7, leading=11.6, spaceAfter=0),
    'source': ParagraphStyle('Source', fontName='Arial', fontSize=8.7, leading=12, spaceAfter=7.5),
    'code': ParagraphStyle('Code', fontName='Courier', fontSize=8.3, leading=12, leftIndent=8, spaceBefore=3, spaceAfter=10),
}

text = SOURCE.read_text(encoding='utf-8')
footnotes = dict(re.findall(r'^\[\^(\d+)\]: (.*)$', text, re.M))
note_short = {
 '1':'Duan et al. (2026), supplied paper; page and section locators in Sources.',
 '2':'Zelikman et al. (2024), Self-Taught Optimizer (STOP).',
 '3':'Zhang et al. (2025), Darwin Godel Machine.',
 '4':'Zhang et al. (2026), HyperAgents, Sections 3 and 5.',
 '5':'Weco AI (2026), AIDE2, research disclosure.',
 '6':'Shi et al. (2026), A-Evolve-Training, Sections 4-5 and Appendix A.',
 '7':'Iacob et al. (2026), Red Queen Godel Machine, v2.',
 '8':'Lin et al. (2026), Harness Updating Is Not Harness Benefit.',
 '9':'Zhang et al. (2026), Library Drift, v3.',
 '10':'Zhao et al. (2025), Absolute Zero, v3.',
 '11':'Fan and Huang (2026), HELIX, one-round study.',
 '12':'Karpathy (2026), autoresearch repository.',
 '13':'Jiang et al. (2026), SEA-Eval.',
 '14':'Zheng et al. (2026), SEAGym.',
}
note_urls = {k: re.findall(r'\]\((https?://[^)]+)\)', v)[-1] for k, v in footnotes.items()}

def inline(value):
    value = escape(value)
    value = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', lambda m: f'<link href="{m[2]}" color="#202020"><u>{m[1]}</u></link>', value)
    value = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', value)
    value = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<i>\1</i>', value)
    value = re.sub(r'`([^`]+)`', r'<font name="Courier" size="9">\1</font>', value)
    value = re.sub(r'(?:\[\^\d+\])+', lambda m: '<super>' + ','.join(f'<link href="{note_urls[n]}">{n}</link>' for n in re.findall(r'\d+', m[0])) + '</super>', value)
    return value

class CitedParagraph(Paragraph):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.note_refs = set()
    def split(self, availWidth, availHeight):
        parts = super().split(availWidth, availHeight)
        for part in parts:
            part.note_refs = self.note_refs
        return parts

def para(value, style='body'):
    p = CitedParagraph(inline(value), styles[style])
    p.note_refs = set(re.findall(r'\[\^(\d+)\]', value))
    return p

class Report(SimpleDocTemplate):
    def beforePage(self):
        self.canv._page_note_refs = set()
    def afterFlowable(self, flowable):
        self.canv._page_note_refs.update(getattr(flowable, 'note_refs', set()))

class FootnoteCanvas(canvas.Canvas):
    def showPage(self):
        self.saveState()
        refs = sorted(getattr(self, '_page_note_refs', set()), key=int)
        self.setFillColor(colors.HexColor('#444444'))
        self.setFont('Arial', 7.1)
        y = 16 + len(refs) * 8.3
        for ref in refs:
            label = f'{ref}. {note_short[ref]}'
            self.drawString(44, y, label)
            width = pdfmetrics.stringWidth(label, 'Arial', 7.1)
            self.linkURL(note_urls[ref], (44, y-1, 44+width, y+7.5), relative=0, thickness=0)
            y -= 8.3
        self.setFont('Arial', 7.5)
        self.drawRightString(A4[0]-44, 15, str(self._pageNumber))
        self.restoreState()
        super().showPage()

story = []
lines = text.splitlines()
i = 0
in_sources = False
width = A4[0] - 88
while i < len(lines):
    line = lines[i].strip()
    if not line:
        i += 1
        continue
    if line.startswith('# '):
        story.append(para(line[2:], 'title')); i += 1; continue
    if line.startswith('## '):
        if line == '## Sources':
            story.append(PageBreak())
            in_sources = True
        story.append(para(line[3:], 'h2')); i += 1; continue
    if line.startswith('### '):
        story.append(para(line[4:], 'h3')); i += 1; continue
    if line.startswith('```'):
        block = []; i += 1
        while i < len(lines) and not lines[i].strip().startswith('```'):
            block.append(lines[i]); i += 1
        story.append(Preformatted('\n'.join(block), styles['code']))
        i += 1; continue
    if line.startswith('|'):
        rows = []
        while i < len(lines) and lines[i].strip().startswith('|'):
            cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
            if not all(re.fullmatch(r':?-+:?', c) for c in cells):
                rows.append(cells)
            i += 1
        cols = len(rows[0])
        if cols == 2: widths = [width * .28, width * .72]
        elif cols == 3: widths = [width * .205, width * .395, width * .4]
        else: widths = [width/cols] * cols
        if rows[0][0] == 'Period': widths = [width*.145, width*.425, width*.43]
        if rows[0][0] == '': widths = [width*.24,width*.38,width*.38]
        cells = [[para(('**'+c+'**') if j==0 and c else c, 'table') for c in row] for j,row in enumerate(rows)]
        table = Table(cells, colWidths=widths, repeatRows=1, hAlign='LEFT')
        table.setStyle(TableStyle([
            ('VALIGN',(0,0),(-1,-1),'TOP'),
            ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#eeeeee')),
            ('LINEBELOW',(0,0),(-1,0),.7,colors.HexColor('#666666')),
            ('LINEBELOW',(0,1),(-1,-1),.25,colors.HexColor('#cccccc')),
            ('LEFTPADDING',(0,0),(-1,-1),6),
            ('RIGHTPADDING',(0,0),(-1,-1),6),
            ('TOPPADDING',(0,0),(-1,-1),6),
            ('BOTTOMPADDING',(0,0),(-1,-1),6),
        ]))
        story.extend([table, Spacer(1,9)])
        continue
    if in_sources and line.startswith('[^'):
        m = re.match(r'\[\^(\d+)\]: (.*)',line)
        story.append(para(f'**{m[1]}.** {m[2]}','source')); i += 1; continue
    block = [line]; i += 1
    while i < len(lines) and lines[i].strip() and not lines[i].startswith(('#','|','```','[^')):
        block.append(lines[i].strip()); i += 1
    story.append(para(' '.join(block)))

doc = Report(str(OUTPUT), pagesize=A4, leftMargin=44, rightMargin=44,
             topMargin=40, bottomMargin=90, title='Recursive Self-Improvement: Capabilities and Experiments',
             author='', pageCompression=1)
doc.build(story, canvasmaker=FootnoteCanvas)
print(OUTPUT)
