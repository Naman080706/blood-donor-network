s=open('build2.py').read()
a=s.index("P('Claude (AI assistant)"); z=s.index("# ---------- PDF ----------")
s=s[:a]+"P('Claude (AI assistant) was used to draft this report.')\n\n"+s[z:]
s=s.replace("'/home/claude/out/Naman_Jain_24BKT0140_Exp1.pdf'","'/home/claude/work/tmp.pdf'")
exec(s)

import re, subprocess
from reportlab.graphics import renderPDF
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
for k,fn in [('bar',bar),('flow',flow)]:
    renderPDF.drawToFile(fn(),k+'.pdf'); subprocess.run(['pdftoppm','-r','220','-png','-singlefile',k+'.pdf',k],check=True)
d=Document()
sec=d.sections[0]; sec.page_width,sec.page_height=Mm(210),Mm(297)
sec.left_margin=sec.right_margin=Mm(20); sec.top_margin=sec.bottom_margin=Mm(18)
st=d.styles['Normal']; st.font.name='Arial'; st.font.size=Pt(11)
for n,sz in [('Title',18),('Heading 1',14),('Heading 2',12),('Heading 3',11),('Caption',9)]:
    x=d.styles[n]; x.font.name='Arial'; x.font.size=Pt(sz); x.font.color.rgb=RGBColor(0x16,0x36,0x5C)
    rf=x.element.get_or_add_rPr().find(qn('w:rFonts'))
    for a_ in list(rf.attrib):
        if 'Theme' in a_: del rf.attrib[a_]
def rich(p,t):
    for i,part in enumerate(re.split(r'</?b>',t)):
        if part: p.add_run(part).bold=bool(i%2)
def shade(c):
    e=OxmlElement('w:shd'); e.set(qn('w:val'),'clear'); e.set(qn('w:fill'),'DCE6F2'); c._tc.get_or_add_tcPr().append(e)
def numbered(items):
    # a fresh numbering instance so each list restarts at 1
    num=d.part.numbering_part.element
    nid=d.styles['List Number'].element.pPr.numPr.numId.val
    aid=num.num_having_numId(nid).abstractNumId.val
    new=num.add_num(aid); new.add_lvlOverride(ilvl=0).add_startOverride(1)
    for t in items:
        p=d.add_paragraph(style='List Number'); rich(p,t)
        np_=p._p.get_or_add_pPr().get_or_add_numPr(); np_.get_or_add_ilvl().val=0; np_.get_or_add_numId().val=new.numId
d.add_paragraph(TITLE,style='Title')
d.add_paragraph('BCSE301P Software Engineering Lab · Faculty: Prof Anil Kumar K, SCOPE, VIT Vellore')
d.add_paragraph('Name: Naman Jain    Registration number: 24BKT0140')
nt=nf=0; brk=False
for b in B:
    k=b[0]
    if k=='page': brk=True
    elif k in('h1','h2','h3'):
        h=d.add_heading(b[1],int(k[1])); h.paragraph_format.page_break_before=brk; brk=False
    elif k=='p': rich(d.add_paragraph(),b[1])
    elif k=='ul':
        for t in b[1]: rich(d.add_paragraph(style='List Bullet'),t)
    elif k=='ol': numbered(b[1])
    elif k=='table':
        nt+=1; rows=b[2]; t=d.add_table(rows=len(rows),cols=len(rows[0]),style='Table Grid'); t.autofit=False
        for j,w in enumerate(b[3]): t.columns[j].width=Mm(w)
        for i,row in enumerate(rows):
            for j,v in enumerate(row):
                c=t.cell(i,j); c.width=Mm(b[3][j]); c.text=''; p=c.paragraphs[0]; p.paragraph_format.space_after=0
                r=p.add_run(v); r.font.size=Pt(8 if len(row)>6 else 9); r.bold=(i==0)
                if i==0: shade(c)
        h=OxmlElement('w:tblHeader'); t.rows[0]._tr.get_or_add_trPr().append(h)
        d.add_paragraph('Table %d: %s'%(nt,b[1]),style='Caption')
    elif k=='fig':
        nf+=1; d.add_picture(b[2]+'.png',width=Mm(170)); d.paragraphs[-1].paragraph_format.keep_with_next=True
        d.add_paragraph('Figure %d: %s'%(nf,b[1]),style='Caption')
fp=sec.footer.paragraphs[0]; fp.alignment=WD_ALIGN_PARAGRAPH.RIGHT; fp.add_run('Experiment 1 · Blood Donor Network · Page ')
f=OxmlElement('w:fldSimple'); f.set(qn('w:instr'),'PAGE'); fp._p.append(f)
d.core_properties.author='Naman Jain'; d.core_properties.title=TITLE
d.save('/home/claude/out/Naman_Jain_24BKT0140_Exp1.docx')
