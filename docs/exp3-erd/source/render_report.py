import pickle, re, subprocess, os
from xml.sax.saxutils import escape
from PIL import Image as PILImage
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.abspath(os.path.join(HERE,'..'))
B=pickle.load(open(os.path.join(HERE,'blocks.pkl'),'rb'))
TITLE='Experiment 3: Requirement modelling using an entity relationship diagram (structural modelling)'
NAME='Naman Jain'; REG='24BKT0140'
SUB='Blood Donor Network · BCSE301P Software Engineering Lab · Faculty: Prof Anil Kumar K, SCOPE, VIT Vellore'
# ---------------- PDF ----------------
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import *
from reportlab.lib.pagesizes import landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
FONTS=[('/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf',['Regular','Bold','Italic','BoldItalic']),('C:/Windows/Fonts/%s',['arial.ttf','arialbd.ttf','ariali.ttf','arialbi.ttf']),('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf',['','-Bold','-Oblique','-BoldOblique'])]
for pat,names in FONTS:
    if all(os.path.exists(pat%x) for x in names):
        for n,x in zip(['L','LB','LI','LBI'],names): pdfmetrics.registerFont(TTFont(n,pat%x))
        break
else: raise SystemExit('No suitable TrueType font found (Liberation Sans, Arial or DejaVu Sans)')
pdfmetrics.registerFont(TTFont('M','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'))
pdfmetrics.registerFontFamily('L',normal='L',bold='LB',italic='LI',boldItalic='LBI')
NAVY=colors.HexColor('#16365C'); GRID=colors.HexColor('#A9B4C2'); HEAD=colors.HexColor('#DCE6F2')
S=lambda n,**k:ParagraphStyle(n,**{'fontName':'L','fontSize':10,'leading':14,'spaceAfter':6,**k})
body=S('b'); cell=S('c',fontSize=8.5,leading=11,spaceAfter=0); hc=S('hc',fontName='LB',fontSize=8.5,leading=11,spaceAfter=0)
hs={'h1':S('h1',fontName='LB',fontSize=13,leading=17,textColor=NAVY,spaceBefore=10,keepWithNext=1),'h2':S('h2',fontName='LB',fontSize=11.5,leading=15,textColor=NAVY,spaceBefore=8,keepWithNext=1),'h3':S('h3',fontName='LB',keepWithNext=1,spaceAfter=2)}
codes=ParagraphStyle('code',fontName='M',fontSize=6.6,leading=8.2,backColor=colors.HexColor('#F4F6F8'),borderPadding=4,spaceBefore=2,spaceAfter=2)
cap=S('cap',fontName='LI',fontSize=8.5,textColor=colors.HexColor('#444444'),spaceBefore=3,spaceAfter=9)
def cellp(c,style): return Paragraph(re.sub(r'&lt;(/?)(b|super|i)&gt;',r'<\1\2>',escape(c)),style)
def table(rows,widths):
    data=[[cellp(c,hc if r==0 else cell) for c in row] for r,row in enumerate(rows)]
    t=Table(data,colWidths=[x*mm for x in widths],repeatRows=1)
    t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.5,GRID),('BACKGROUND',(0,0),(-1,0),HEAD),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4)]))
    return t
def image(path,wmm,maxh=215):
    w,h=PILImage.open(path).size; wd=wmm*mm; hd=wd*h/w
    if hd>maxh*mm: hd=maxh*mm; wd=hd*w/h
    return Image_(path,wd,hd)
from reportlab.platypus import Image as Image_
st=[Paragraph(TITLE,S('t',fontName='LB',fontSize=18,leading=23,textColor=NAVY)),Paragraph(SUB,body),Paragraph(f'Name: {NAME}   Registration number: {REG}',body),HRFlowable(width='100%',color=NAVY)]
nt=nf=nc=0
for b in B:
    k=b[0]
    if k=='page': st.append(PageBreak())
    elif k in hs:
        if k=='h2': st.append(CondPageBreak(105*mm))
        st.append(Paragraph(b[1],hs[k]))
    elif k=='p': st.append(Paragraph(b[1],body))
    elif k in('ul','ol'): st.append(ListFlowable([Paragraph(x,S('li',spaceAfter=1)) for x in b[1]],bulletType='bullet' if k=='ul' else '1',bulletFontName='L',bulletFontSize=9,leftIndent=14,spaceAfter=6))
    elif k=='table':
        nt+=1; c=Paragraph('Table %d: %s'%(nt,b[1]),cap); t=table(b[2],b[3])
        if len(b[2])<=14: st.append(KeepTogether([t,c]))
        else: st+=[t,c]
    elif k=='img':
        nf+=1; st.append(KeepTogether([image(b[2],b[3]),Paragraph('Figure %d: %s'%(nf,b[1]),cap)]))
    elif k=='land':
        nf+=1; st+=[NextPageTemplate('L'),PageBreak(),Paragraph('6.4 Conceptual ERD (Chen notation)',hs['h2']),image(b[2],262,160),Paragraph('Figure %d: %s'%(nf,b[1]),cap),NextPageTemplate('P'),PageBreak()]
    elif k=='code':
        nc+=1; st.append(KeepTogether([Preformatted(b[2],codes),Paragraph('Listing %d: %s'%(nc,b[1]),cap)]))
def foot(c,d):
    w=c._pagesize[0]; c.setFont('L',8); c.setFillColor(colors.grey); c.drawString(20*mm,11*mm,'Experiment 3 · Blood Donor Network'); c.drawRightString(w-20*mm,11*mm,'Page %d'%d.page)
PDF=f'{OUT}/exp3-erd-report.pdf'
doc=BaseDocTemplate(PDF,pagesize=A4,title=TITLE,author=NAME)
pw,ph=A4
doc.addPageTemplates([PageTemplate(id='P',frames=[Frame(20*mm,18*mm,pw-40*mm,ph-36*mm,id='fp')],onPage=foot,pagesize=A4),
                      PageTemplate(id='L',frames=[Frame(15*mm,16*mm,ph-30*mm,pw-30*mm,id='fl')],onPage=foot,pagesize=landscape(A4))])
doc.build(st)
# ---------------- DOCX ----------------
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d=Document(); sec=d.sections[0]; sec.page_width,sec.page_height=Mm(210),Mm(297); sec.left_margin=sec.right_margin=Mm(20); sec.top_margin=sec.bottom_margin=Mm(18)
d.styles['Normal'].font.name='Arial'; d.styles['Normal'].font.size=Pt(11)
for n,sz in [('Title',18),('Heading 1',14),('Heading 2',12),('Heading 3',11),('Caption',9)]:
    x=d.styles[n]; x.font.name='Arial'; x.font.size=Pt(sz); x.font.color.rgb=RGBColor(0x16,0x36,0x5C)
    rf=x.element.get_or_add_rPr().find(qn('w:rFonts'))
    for a_ in list(rf.attrib):
        if 'Theme' in a_: del rf.attrib[a_]
def rich(p,t):
    for part in re.split(r'(</?(?:b|i|super)>)',t):
        pass
    bold=ital=sup=False
    for part in re.split(r'(</?(?:b|i|super)>)',t):
        if part=='<b>':bold=True
        elif part=='</b>':bold=False
        elif part=='<i>':ital=True
        elif part=='</i>':ital=False
        elif part=='<super>':sup=True
        elif part=='</super>':sup=False
        elif part:
            r=p.add_run(part); r.bold=bold; r.italic=ital; r.font.superscript=sup
def shade(c):
    e=OxmlElement('w:shd'); e.set(qn('w:val'),'clear'); e.set(qn('w:fill'),'DCE6F2'); c._tc.get_or_add_tcPr().append(e)
def numbered(items):
    num=d.part.numbering_part.element; nid=d.styles['List Number'].element.pPr.numPr.numId.val
    aid=num.num_having_numId(nid).abstractNumId.val; new=num.add_num(aid); new.add_lvlOverride(ilvl=0).add_startOverride(1)
    for t in items:
        p=d.add_paragraph(style='List Number'); rich(p,t); np_=p._p.get_or_add_pPr().get_or_add_numPr(); np_.get_or_add_ilvl().val=0; np_.get_or_add_numId().val=new.numId
d.add_paragraph(TITLE,style='Title'); d.add_paragraph(SUB); d.add_paragraph(f'Name: {NAME}    Registration number: {REG}')
nt=nf=nc=0; brk=False
for b in B:
    k=b[0]
    if k=='page': brk=True
    elif k in('h1','h2','h3'):
        h=d.add_heading(re.sub(r'</?\w+>','',b[1]),int(k[1])); h.paragraph_format.page_break_before=brk; brk=False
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
                r=p.add_run(re.sub(r'</?\w+>','',v)); r.font.size=Pt(8 if len(row)>5 else 9); r.bold=(i==0)
                if i==0: shade(c)
        t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
        d.add_paragraph('Table %d: %s'%(nt,b[1]),style='Caption')
    elif k=='land':
        nf+=1
        from docx.enum.section import WD_SECTION, WD_ORIENT
        ns=d.add_section(WD_SECTION.NEW_PAGE); ns.orientation=WD_ORIENT.LANDSCAPE; ns.page_width,ns.page_height=Mm(297),Mm(210); ns.left_margin=ns.right_margin=Mm(12); ns.top_margin=ns.bottom_margin=Mm(12)
        d.add_heading('6.4 Conceptual ERD (Chen notation)',2)
        d.add_picture(b[2],width=Mm(265)); d.paragraphs[-1].paragraph_format.keep_with_next=True
        d.add_paragraph('Figure %d: %s'%(nf,b[1]),style='Caption')
        ps=d.add_section(WD_SECTION.NEW_PAGE); ps.orientation=WD_ORIENT.PORTRAIT; ps.page_width,ps.page_height=Mm(210),Mm(297); ps.left_margin=ps.right_margin=Mm(20); ps.top_margin=ps.bottom_margin=Mm(18)
    elif k=='code':
        nc+=1
        for ln in b[2].split('\n'):
            p=d.add_paragraph(); p.paragraph_format.space_after=Pt(0); r=p.add_run(ln if ln else ' '); r.font.name='Courier New'; r.font.size=Pt(7)
        d.add_paragraph('Listing %d: %s'%(nc,b[1]),style='Caption')
    elif k=='img':
        nf+=1; w,h=PILImage.open(b[2]).size; wm=b[3]
        if wm*h/w>225: wm=225*w/h
        d.add_picture(b[2],width=Mm(wm)); d.paragraphs[-1].paragraph_format.keep_with_next=True
        d.add_paragraph('Figure %d: %s'%(nf,b[1]),style='Caption')
fp=sec.footer.paragraphs[0]; fp.alignment=WD_ALIGN_PARAGRAPH.RIGHT; fp.add_run('Experiment 3 · Blood Donor Network · Page ')
f=OxmlElement('w:fldSimple'); f.set(qn('w:instr'),'PAGE'); fp._p.append(f)
d.core_properties.author=NAME; d.core_properties.title=TITLE
DOCX=f'{OUT}/exp3-erd-report.docx'; d.save(DOCX)
# ---------------- Markdown ----------------
mi=lambda t:re.sub(r'<super>(.*?)</super>',r'^\1',re.sub(r'</?[bi]>','**',t))
o=[f'# {TITLE}','',SUB,'',f'Name: {NAME} · Registration number: {REG}','']
for b in B:
    k=b[0]
    if k in('h1','h2','h3'): o+=['#'*(int(k[1])+1)+' '+b[1],'']
    elif k=='p': o+=[mi(b[1]),'']
    elif k in('ul','ol'): o+=[('- ' if k=='ul' else '%d. '%(i+1))+mi(x) for i,x in enumerate(b[1])]+['']
    elif k=='table':
        r=b[2]; o+=['| '+' | '.join(c.replace('|','/') for c in r[0])+' |','|'+' --- |'*len(r[0])]+['| '+' | '.join(mi(c).replace('|','/') for c in x)+' |' for x in r[1:]]+['','*Table: %s*'%b[1],'']
    elif k in('img','land'): o+=[f'![{b[1]}]({os.path.basename(b[2])})','',f'*Figure: {b[1]}*','']
    elif k=='code': o+=['```sql' if 'query' in b[1].lower() or 'schema' in b[1].lower() else '```',b[2],'```','',f'*Listing: {b[1]}*','']
open(f'{OUT}/exp3-erd-report.md','w').write('\n'.join(o))
print('written',PDF,DOCX)
