import os, csv, shutil
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import *
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon

F='/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf'
for n,s in [('L','Regular'),('LB','Bold'),('LI','Italic'),('LBI','BoldItalic')]: pdfmetrics.registerFont(TTFont(n,F%s))
pdfmetrics.registerFontFamily('L',normal='L',bold='LB',italic='LI',boldItalic='LBI')

NAVY=colors.HexColor('#16365C'); GRID=colors.HexColor('#A9B4C2'); HEAD=colors.HexColor('#DCE6F2')
MODELS=['Waterfall','V-Model','Incremental','Spiral','Prototyping','Scrum']
CRIT=[('Risk control',30,[1,3,3,5,3,3]),('Handles changing requirements',20,[1,1,3,4,4,5]),
('Documentation and traceability',15,[5,5,3,4,2,2]),('Early working release',15,[1,1,4,2,3,5]),
('Frequent user feedback',10,[1,1,3,3,5,4]),('Fits a solo developer',10,[4,3,5,1,4,3])]
TOT=[sum(w*s[i] for _,w,s in CRIT)/100 for i in range(6)]
assert [round(t,2) for t in TOT]==[1.9,2.4,3.35,3.6,3.35,3.65], TOT

# ---------- content blocks, shared by PDF and Markdown ----------
B=[]
H1=lambda t:B.append(('h1',t)); H2=lambda t:B.append(('h2',t)); H3=lambda t:B.append(('h3',t))
P=lambda t:B.append(('p',t)); UL=lambda l:B.append(('ul',l)); OL=lambda l:B.append(('ol',l))
T=lambda cap,rows,w:B.append(('table',cap,rows,w)); FIG=lambda cap,k:B.append(('fig',cap,k))

H1('1. Experiment number, title and date')
P('Experiment 1: Analysis and identification of suitable process models. Date: 9 December 2026.')
H1('2. Aim')
P('To analyse the characteristics of the Blood Donor Network project and select, with written justification, the most suitable software process model.')
H1('3. Tools used (with versions)')
T('Tools',[['Tool','Purpose','Version used'],['LibreOffice Writer, MS Word or Google Docs','Report','____________'],['LibreOffice Calc or Excel','Decision matrix','____________'],['Git and GitHub','Repository','____________'],['GitHub Projects','Scrum board','Web service']],[70,55,45])
H1('4. Brief theory')
P('A process model describes what activities a team carries out to build software, in what order, and what each one produces. No single model suits every project.')
P('<b>Sequential models</b> such as Waterfall and the V-Model finish one phase before the next. They give clear documents but make late changes costly. The V-Model also pairs each development phase with a level of testing.')
P('<b>Evolutionary models</b> build understanding over repeated passes. Incremental delivery adds features in planned portions, prototyping clarifies unclear needs, and the Spiral model begins each cycle by analysing risk. The Unified Process is a use-case-driven iterative model.')
P('<b>Agile methods</b> such as Scrum, Extreme Programming and Kanban favour short feedback loops and working software. The choice depends mainly on how stable the requirements are, how risky the project is and how often users can respond.')
H1('5. Procedure followed, including deviations')
OL(['Described the project, its users and its main features.','Rated six project factors from 1 (low) to 5 (high).','Shortlisted six process models.','Set selection weights totalling 100.','Scored each model from 1 to 5 against each criterion.','Calculated weighted scores in a spreadsheet.','Selected the model and combined the two closest.','Tailored the model and wrote the report.'])
P('<b>Deviations from the lab sheet:</b>')
UL(['The project is done by one student, so all four roles are held by one person.','Weights were not agreed by a team, and "fits a 4-person team" was replaced with "fits a solo developer".','Teammate review of pull requests is replaced by a self-review checklist, with a classmate or faculty review where possible.','Daily stand-up is replaced by a short written log.'])

H1('6. Outputs: process-model report')
H2('6.1 Project title, team members and roles')
P('<b>Project:</b> Blood Donor Network (project 9)')
T('Member and roles',[['Name','Registration number','Roles held'],['Naman Jain','24BKT0140','Product owner, Architect, Quality lead, Scrum master and repository owner']],[35,40,95])
H2('6.2 Project description')
P('Blood Donor Network is a web and mobile system that helps hospitals and blood banks find suitable donors quickly. Donors register, give consent and keep their availability and location up to date. A hospital raises a request with blood group, units and urgency. The system shortlists donors by blood group compatibility and distance, then alerts them through an SMS service. Blood banks verify donors, record donations and update stock. The system only finds and contacts potential donors. Medical screening and cross-matching remain with qualified staff.')
T('Actors',[['Actor','What they do'],['Donor','Registers, sets availability, accepts or declines requests, views donation history'],['Hospital','Raises urgent and planned requests, tracks responses'],['Blood bank','Verifies donors and hospital accounts, records donations, manages stock'],['SMS service (external)','Delivers alerts and returns delivery status']],[45,125])
P('<b>In scope:</b> registration, requests, matching, SMS alerts, response tracking, donation history and stock updates. <b>Out of scope:</b> laboratory testing, patient medical records and payments.')
H2('6.3 Project characteristics')
T('Ratings of the six factors',[['Factor','Rating','Reason'],['Requirement clarity','3','Core flow is clear; eligibility and escalation rules need confirmation'],['Expected requirement change','4','Matching radius, urgency levels and alert rules will change after trials'],['Technical risk','4','Matching, location, SMS delivery and privacy can each fail'],['Need for early delivery','3','An early demo helps, but there is no fixed launch event'],['Availability of users for feedback','2','Hospital and blood bank staff are busy'],['Need for documentation or compliance','4','Health and location data require consent records']],[55,18,97])
H2('6.4 Models considered')
T('Shortlisted models',[['Model','How it works','Strength here','Weakness here'],['Waterfall','Phases run once, in sequence','Complete documentation','Cannot absorb changing rules'],['V-Model','Each phase has a matching test level','Traceability for safety features','Change is expensive'],['Incremental','Planned increments add features','Registration can ship first','Architecture may not be planned up front'],['Spiral','Cycles of planning, risk analysis, building, evaluation','Tackles risks first','Too heavy for one person'],['Prototyping','Quick model clarifies requirements','Tests screens early','Prototype may be mistaken for product'],['Scrum','Fixed-length sprints deliver increments','Handles change well','Light documentation; designed for teams']],[28,56,42,44])
H2('6.5 Weighted decision matrix')
T('Weighted decision matrix (scores from 1 to 5)',[['Criterion','Weight']+MODELS]+[[n,str(w)]+[str(x) for x in s] for n,w,s in CRIT]+[['Weighted score','100']+['%.2f'%t for t in TOT]],[44,16,19,17,21,16,21,16])
P('Weighted score = Σ (weight × score) ÷ 100.')
UL(['Scrum = (30×3 + 20×5 + 15×2 + 15×5 + 10×4 + 10×3) ÷ 100 = <b>3.65</b>','Spiral = (30×5 + 20×4 + 15×4 + 15×2 + 10×3 + 10×1) ÷ 100 = <b>3.60</b>'])
FIG('Weighted score of each model','bar')
P('<b>Sensitivity check:</b> moving 5 points of weight from early release to risk control gives Spiral 3.75 and Scrum 3.55. The two are close, so they are combined.')
H2('6.6 Selected model and justification')
P('The selected model is <b>Scrum adapted for one person, with risk-driven planning</b> borrowed from the Spiral model.')
OL(['<b>Rules will change.</b> Matching radius, urgency levels and alerts can be re-prioritised in the backlog.','<b>Risks are concentrated.</b> Matching, SMS delivery and privacy are tested early and reviewed every sprint.','<b>A working core arrives early.</b> Registration and a basic request flow can be shown before advanced matching.','<b>It can be kept light.</b> Meetings shrink to short written notes, unlike a full Spiral cycle.','<b>Documentation is covered.</b> Each story links to its diagrams and test cases.'])
FIG('Tailored process: one sprint per experiment','flow')
H2('6.7 Tailoring')
P('<b>Iteration length:</b> one week, one sprint per experiment. Sprint 0 is a one-week prototype of the request flow plus trials of SMS delivery and distance matching. At most two cards are in progress at once.')
T('Ceremonies',[['Ceremony','When','Output'],['Sprint planning with risk review','Start of sprint','Sprint backlog and top three risks'],['Daily written log','Each working day','Progress and blockers'],['Sprint review','Lab session','Demo and feedback'],['Retrospective','End of sprint','One improvement to try']],[60,40,70])
T('Artefacts and tools for Experiments 2 to 10',[['Experiment','Artefacts','Tools'],['2','Work breakdown structure, Gantt chart','ProjectLibre'],['3','Entity-relationship model, schema','MySQL Workbench'],['4','Data flow diagrams, data dictionary','draw.io'],['5','State and activity diagrams','Modelio or draw.io'],['6','Use case and class diagrams','Modelio'],['7','Interaction diagrams','Modelio'],['8','Architecture model','Modelio or draw.io'],['9','Test cases and results','JUnit, Selenium, JMeter'],['10','User interface design','To be confirmed']],[24,90,56])
P('<b>Definition of done:</b> self-review checklist passed, merged by pull request, linked diagrams updated and test cases recorded.')
H2('6.8 Risks of the chosen model and project')
T('Risks and mitigation',[['Risk','Mitigation'],['Scrum is designed for teams; one person holds every role','Plan and review on fixed days; ask a classmate or faculty to review'],['Illness or exams stop all progress','Keep sprints small and leave spare capacity'],['Documentation falls behind','Diagram updates are part of the definition of done'],['Scope grows between sprints','Add work only at sprint planning'],['Little feedback from hospital staff','Use a proxy user and ask faculty for one domain review'],['An unsuitable donor is shortlisted','Test compatibility rules fully; staff confirm before donation'],['Donor contact or location data leaks','Role-based access, consent records, contact shared only after acceptance'],['SMS alerts are late or fail','Track delivery, retry, then alert the next donors'],['Availability or location is out of date','Ask donors to reconfirm periodically'],['False or repeated requests','Only verified hospitals can raise requests']],[72,98])
H2('6.9 Initial product backlog')
STORIES=[('donor','register with my blood group and consent','I can be contacted','Must','Account'),('donor','set my availability','I am alerted only when I can help','Must','Account'),('blood bank','verify donors','records are trustworthy','Must','Trust'),('blood bank','approve hospital accounts','false requests are blocked','Must','Trust'),('hospital','raise an urgent request','suitable donors are alerted','Must','Requests'),('hospital','have donors matched by blood group and distance','the nearest suitable people are contacted first','Must','Matching'),('donor','accept or decline a request','the hospital knows my answer','Must','Requests'),('hospital','track responses','I know how many donors are coming','Should','Requests'),('hospital','see SMS delivery status','I can act when alerts fail','Should','Alerts'),('hospital','close a fulfilled request','donors stop being alerted','Should','Requests'),('blood bank','record donations and update stock','availability is accurate','Should','Stock'),('donor','view my donation history','I can track my donations','Could','Account')]
T('Product backlog',[['ID','User story','Priority']]+[['US%02d'%(i+1),'As a %s, I want to %s, so that %s.'%s[:3],s[3]] for i,s in enumerate(STORIES)],[16,132,22])
P('Board columns: Backlog, Sprint, In progress, Review, Done.')

H1('7. Consistency check against earlier experiments')
P('This is the first experiment, so there are no earlier outputs. The report was checked against itself:')
T('Internal consistency',[['Check','Result'],['Every actor appears in at least one user story or alert flow','Donor, hospital and blood bank have stories; SMS service is in US09'],['Backlog stays within scope','No testing, patient record or payment stories'],['Weights total 100','Yes'],['Matrix matches the selected model','Scrum 3.65 ranks first; Spiral 3.60 is combined']],[80,90])
H1('8. Result')
P('Six process models were compared for Blood Donor Network using a weighted decision matrix. Scrum scored 3.65 and Spiral 3.60. The project will use Scrum adapted for one developer, with one-week sprints, a one-week Sprint 0 and risk review at every sprint planning.')
H1('9. Repository link and tag')
P('Repository: ______________________________________')
P('Tag: exp1-final')
H1('10. AI-use declaration')
P('Claude (AI assistant) was used to draft this report, including the decision matrix and the viva answers.')
P('Changes I made: ______________________________________')

# ---------- PDF ----------
S=lambda n,**k:ParagraphStyle(n,**{'fontName':'L','fontSize':10,'leading':14,'spaceAfter':6,**k})
body=S('b'); cell=S('c',fontSize=8.5,leading=11,spaceAfter=0); hc=S('hc',fontName='LB',fontSize=8.5,leading=11,spaceAfter=0)
hs={'h1':S('h1',fontName='LB',fontSize=13,leading=17,textColor=NAVY,spaceBefore=10,keepWithNext=1),'h2':S('h2',fontName='LB',fontSize=11.5,leading=15,textColor=NAVY,spaceBefore=8,keepWithNext=1),'h3':S('h3',fontName='LB',keepWithNext=1)}
cap=S('cap',fontName='LI',fontSize=8.5,textColor=colors.HexColor('#444444'),spaceBefore=3,spaceAfter=9)
def bar():
    d=Drawing(170*mm,62*mm); W=170*mm; step=W/6
    for i,(m,t) in enumerate(zip(MODELS,TOT)):
        x=i*step+step*.22; h=t/5*48*mm
        d.add(Rect(x,9*mm,step*.56,h,fillColor=NAVY if m=='Scrum' else colors.HexColor('#8FA9C9'),strokeColor=None))
        d.add(String(x+step*.28,9*mm+h+3,'%.2f'%t,textAnchor='middle',fontName='LB',fontSize=8.5))
        d.add(String(x+step*.28,3*mm,m,textAnchor='middle',fontName='L',fontSize=8.5))
    d.add(Line(0,9*mm,W,9*mm,strokeColor=GRID)); return d
def flow():
    d=Drawing(170*mm,38*mm); w=29*mm; g=6.25*mm; y=14*mm
    lab=[('Sprint 0','prototype, risks'),('Plan','and risk review'),('Build','one experiment'),('Review','demo, feedback'),('Retrospective','one improvement')]
    for i,(a,b) in enumerate(lab):
        x=i*(w+g); d.add(Rect(x,y,w,17*mm,rx=4,ry=4,fillColor=HEAD,strokeColor=NAVY))
        d.add(String(x+w/2,y+10*mm,a,textAnchor='middle',fontName='LB',fontSize=8.5))
        d.add(String(x+w/2,y+5*mm,b,textAnchor='middle',fontName='L',fontSize=7.5))
        if i<4:
            e=x+w+g; m=y+8.5*mm; d.add(Line(x+w,m,e-3,m,strokeColor=NAVY)); d.add(Polygon([e,m,e-4,m+2.5,e-4,m-2.5],fillColor=NAVY,strokeColor=None))
    a=4*(w+g)+w/2; z=(w+g)+w/2
    d.add(Line(a,y,a,6*mm,strokeColor=NAVY)); d.add(Line(a,6*mm,z,6*mm,strokeColor=NAVY)); d.add(Line(z,6*mm,z,y-3,strokeColor=NAVY))
    d.add(Polygon([z,y,z-2.5,y-4,z+2.5,y-4],fillColor=NAVY,strokeColor=None))
    d.add(String((a+z)/2,1*mm,'next sprint',textAnchor='middle',fontName='LI',fontSize=8)); return d
def table(rows,widths):
    data=[[Paragraph(escape(c),hc if r==0 else cell) for c in row] for r,row in enumerate(rows)]
    t=Table(data,colWidths=[x*mm for x in widths],repeatRows=1)
    t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.5,GRID),('BACKGROUND',(0,0),(-1,0),HEAD),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4)]))
    return t
def pdf(path,blocks,title,cover=True):
    st=[]; nt=nf=0
    if cover:
        st+=[Paragraph(title,S('t',fontName='LB',fontSize=18,leading=23,textColor=NAVY)),Paragraph('BCSE301P Software Engineering Lab · Faculty: Prof Anil Kumar K, SCOPE, VIT Vellore',body),Paragraph('Name: Naman Jain   Registration number: 24BKT0140',body),HRFlowable(width='100%',color=NAVY)]
    for b in blocks:
        k=b[0]
        if k=='h2': st.append(CondPageBreak(65*mm))
        if k=='page': st.append(PageBreak())
        elif k in hs: st.append(Paragraph(b[1],hs[k]))
        elif k=='p': st.append(Paragraph(b[1],body))
        elif k in('ul','ol'): st.append(ListFlowable([Paragraph(x,S('li',spaceAfter=1)) for x in b[1]],bulletType='bullet' if k=='ul' else '1',bulletFontName='L',bulletFontSize=9,leftIndent=14,spaceAfter=6))
        elif k=='table':
            nt+=1; c=Paragraph('Table %d: %s'%(nt,b[1]),cap); t=table(b[2],b[3])
            st.append(KeepTogether([t,c]) if len(b[2])<=14 else t)
            if len(b[2])>14: st.append(c)
        elif k=='fig':
            nf+=1; st.append(KeepTogether([bar() if b[2]=='bar' else flow(),Paragraph('Figure %d: %s'%(nf,b[1]),cap)]))
    def foot(c,d):
        c.setFont('L',8); c.setFillColor(colors.grey); c.drawString(20*mm,11*mm,'Experiment 1 · Blood Donor Network'); c.drawRightString(190*mm,11*mm,'Page %d'%d.page)
    SimpleDocTemplate(path,pagesize=A4,leftMargin=20*mm,rightMargin=20*mm,topMargin=18*mm,bottomMargin=18*mm,title=title,author='Naman Jain').build(st,onFirstPage=foot,onLaterPages=foot)

import re
def md_i(t): return re.sub(r'</?b>','**',t)
def md(blocks,title):
    o=['# '+title,'']
    for b in blocks:
        k=b[0]
        if k in('h1','h2','h3'): o+=['#'*(int(k[1])+1)+' '+b[1],'']
        elif k=='p': o+=[md_i(b[1]),'']
        elif k in('ul','ol'): o+=[('- ' if k=='ul' else '%d. '%(i+1))+md_i(x) for i,x in enumerate(b[1])]+['']
        elif k=='table':
            r=b[2]; o+=['| '+' | '.join(r[0])+' |','|'+' --- |'*len(r[0])]+['| '+' | '.join(x)+' |' for x in r[1:]]+['','*Table: %s*'%b[1],'']
        elif k=='fig' and b[2]=='flow': o+=['```mermaid','flowchart LR','  A[Sprint 0] --> B[Plan and risk review] --> C[Build] --> D[Review] --> E[Retrospective] --> B','```','','*Figure: %s*'%b[1],'']
    return '\n'.join(o)

# ---------- viva notes ----------
TITLE='Process model selection for Blood Donor Network'
MAIN=B; B2=[]; B=B2
for q,a in [('Why is Waterfall a poor fit for most web applications today?','Web requirements keep changing as users try the system. Waterfall fixes them early and shows working software only near the end, so mistakes are found late and cost more.'),
('How does the V-Model link each development phase to a test level?','Requirements pair with acceptance testing, system design with system testing, architecture with integration testing, and module design with unit testing. Tests are planned while the matching phase is done.'),
('What is the difference between incremental and iterative development?','Incremental adds new parts of the system one after another. Iterative revisits and refines the same parts. Scrum does both.'),
('Why is risk analysis central to the spiral model?','Each cycle identifies the biggest uncertainty and reduces it before more money and effort are committed. Risk decides what the cycle does.'),
('When should a prototype be thrown away rather than evolved?','When it was built quickly only to learn requirements, without proper design, security or testing. Evolve it only if it was built to product quality.'),
('Name the Scrum roles, events and artefacts.','Roles: Product Owner, Scrum Master, Developers. Events: Sprint, Sprint Planning, Daily Scrum, Sprint Review, Sprint Retrospective. Artefacts: Product Backlog, Sprint Backlog, Increment.'),
('Which XP practices support quality, and how?','Test-first development catches defects early, pair programming gives continuous review, continuous integration exposes clashes quickly, and refactoring with simple design keeps code maintainable.'),
('Can a team combine two process models? Give an example.','Yes. This project uses Scrum sprints with Spiral-style risk review at each planning session.'),
('Why did you choose Scrum when you work alone?','It gives a backlog, short goals and regular review. I drop the team ceremonies that add nothing for one person. It is an adaptation, not textbook Scrum.'),
('Why is Spiral so close to Scrum?','Risk control has the highest weight and Spiral scores best on it. A 5-point weight shift puts Spiral ahead.')]:
    H3(q); P(a)
VIVA=B2
B=MAIN
B.append(('page',))
H1('Appendix A: Decision matrix spreadsheet')
rank=[sorted(TOT,reverse=True).index(t)+1 for t in TOT]
T('Sheet "Matrix"',[['Criterion','Weight']+MODELS]+[[n,str(w)]+[str(x) for x in sc] for n,w,sc in CRIT]+[['Weighted score (out of 5)','100']+['%.2f'%t for t in TOT],['Rank','']+[str(r) for r in rank]],[44,16,19,17,21,16,21,16])
P('Weight check: OK (total 100). Top model: Scrum.')
adj=[t+5*(CRIT[0][2][i]-CRIT[3][2][i])/100 for i,t in enumerate(TOT)]
T('Sheet "Sensitivity": 5 points moved from early release to risk control',[['Model','Base score','Adjusted score']]+[[m,'%.2f'%t,'%.2f'%v] for m,t,v in zip(MODELS,TOT,adj)],[70,50,50])
T('Formulas used (column C shown; D to H follow the same pattern)',[['Cell','Formula'],['Matrix B8','=SUM(B2:B7)'],['Matrix C8','=SUMPRODUCT($B$2:$B$7,C2:C7)/100'],['Matrix C9','=RANK(C8,$C$8:$H$8)'],['Matrix B11','=IF(B8=100,"OK","Weights must total 100")'],['Matrix B12','=INDEX(C1:H1,MATCH(MAX(C8:H8),C8:H8,0))'],['Sensitivity C4','=B4+$B$1*(Matrix!C2-Matrix!C5)/100']],[40,130])
H1('Appendix B: Viva questions and answers')
B.extend(VIVA)
pdf('/home/claude/out/Naman_Jain_24BKT0140_Exp1.pdf',B,TITLE)
