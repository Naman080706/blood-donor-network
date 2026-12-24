import os, re, csv, shutil, subprocess
from xml.sax.saxutils import escape
from data import *
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.abspath(os.path.join(HERE,'..'))
f1=lambda x:'%.1f'%x
d2=lambda d:d.strftime('%d %b %Y')
TITLE='Experiment 2: Work breakdown structure and estimation'
# ---------- dictionary ----------
DICT=[('1.1.1','Registration form and validation','Donor enters name, blood group, contact and location; the system validates each field and saves the donor.','Registration screen and API with field validation','Developer','A donor with valid data is saved; invalid blood group, phone or missing consent is rejected with a clear message.'),
('2.1.1','Raise blood request','Hospital creates a request with blood group, units, urgency and needed-by time.','Request form and API','Developer','Only an approved hospital can submit; a request with all fields is stored with status Open.'),
('3.1.1','Blood group compatibility rules','Rules that decide which donor groups can serve a requested group.','Rules module with unit tests','Developer','All 8 requested groups return the correct donor groups in a test table agreed with the product owner.'),
('3.1.2','Distance ranking','Orders eligible donors by distance from the hospital and filters out unavailable ones.','Ranking function and test data','Architect','For 20 sample donors the order matches hand-calculated distances; unavailable donors never appear.'),
('3.2.1','SMS gateway integration','Sends an alert to shortlisted donors through the external SMS service.','SMS client with configuration and a test message','Developer','A test alert reaches a test phone within 1 minute and the gateway response is stored.'),
('4.1.1','Donor verification','Blood bank staff confirm a registered donor before the donor can be alerted.','Verification screen and status field','Developer','Only verified donors are matched; every verification records who did it and when.'),
('5.1.1','Database schema','Tables, keys and constraints for donors, hospitals, requests, responses, donations and stock.','Schema script and entity-relationship model','Architect','Schema creates without errors and every story in the backlog can be stored and retrieved.'),
('5.2.1','Testing','Test plan, test cases and results for all modules.','Test cases, results and defect list','Quality lead','Every Must story has at least one passing test; no open critical defect.')]
assert all(d[0] in W for d in DICT)
# ---------- excel ----------
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
wb=Workbook(); thin=Side(style='thin',color='A9B4C2'); bd=Border(left=thin,right=thin,top=thin,bottom=thin); fill=PatternFill('solid',fgColor='DCE6F2')
def put(sh,r,c,v,fmt=None,blue=False,bold=False,head=False):
    x=sh.cell(r,c,v); x.font=Font(name='Arial',color='0000FF' if blue else '000000',bold=bold or head); x.border=bd; x.alignment=Alignment(wrap_text=True,vertical='top')
    if head: x.fill=fill
    if fmt: x.number_format=fmt
    return x
sz=wb.active; sz.title='Size'
put(sz,1,1,'Module',head=True); put(sz,1,2,'Size (KLOC)',head=True)
for r,(n,k) in enumerate(SIZE,2): put(sz,r,1,n); put(sz,r,2,k,'0.0',blue=True)
put(sz,7,1,'Total',bold=True); put(sz,7,2,'=SUM(B2:B6)','0.0',bold=True)
put(sz,9,1,'Sizes are my own analogy-based estimate (assumption), not measured code.')
co=wb.create_sheet('COCOMO')
inp=[('Size (KLOC)','=Size!B7','0.0',False),('a (organic)',2.4,'0.0',True),('b (organic)',1.05,'0.00',True),('c (organic)',2.5,'0.0',True),('d (organic)',0.38,'0.00',True),('Cost per person-month (Rs, assumption)',RATE,'#,##0',True),('Working days per person-month (assumption)',DPM,'0',True),('Hours per working day (assumption)',DAY,'0',True)]
put(co,1,1,'Input',head=True); put(co,1,2,'Value',head=True)
for r,(n,v,f,b) in enumerate(inp,2): put(co,r,1,n); put(co,r,2,v,f,blue=b)
out=[('Effort E (person-months) = a x KLOC^b','=B3*B2^B4','0.00'),('Duration D (months) = c x E^d','=B5*B11^B6','0.00'),('Average staff = E / D','=B11/B12','0.00'),('Cost (Rs) = E x rate','=B11*B7','#,##0'),('Cost (Rs lakh)','=B14/100000','0.00'),('PERT effort: sum of Te (person-months)','=PERT!G27/B8','0.00'),('PERT effort as % of COCOMO effort','=B16/B11','0%')]
put(co,10,1,'Output',head=True); put(co,10,2,'Value',head=True)
for r,(n,fm,f) in enumerate(out,11): put(co,r,1,n); put(co,r,2,fm,f,bold=True)
pt=wb.create_sheet('PERT')
for c,h in enumerate(['ID','Work package','Branch','O (days)','M (days)','P (days)','Te (days)','Sigma (days)','Variance','Hours','8 to 80 h?'],1): put(pt,1,c,h,head=True)
for r,w in enumerate(WP,2):
    put(pt,r,1,w[0]); put(pt,r,2,w[1]); put(pt,r,3,int(w[0][0]))
    for c,v in zip((4,5,6),w[2:5]): put(pt,r,c,v,blue=True)
    put(pt,r,7,f'=(D{r}+4*E{r}+F{r})/6','0.0'); put(pt,r,8,f'=(F{r}-D{r})/6','0.00'); put(pt,r,9,f'=H{r}^2','0.00'); put(pt,r,10,f'=G{r}*COCOMO!$B$9','0.0'); put(pt,r,11,f'=IF(AND(J{r}>=8,J{r}<=80),"OK","Check")')
put(pt,27,2,'Total',bold=True); put(pt,27,7,'=SUM(G2:G26)','0.0',bold=True); put(pt,27,9,'=SUM(I2:I26)','0.00',bold=True)
put(pt,1,13,'Branch',head=True); put(pt,1,14,'Name',head=True); put(pt,1,15,'Te total (days)',head=True)
for r,(b,n) in enumerate(BR.items(),2): put(pt,r,13,int(b)); put(pt,r,14,n); put(pt,r,15,f'=SUMIF($C$2:$C$26,M{r},$G$2:$G$26)','0.0')
put(pt,8,14,'Total',bold=True); put(pt,8,15,'=SUM(O2:O7)','0.0',bold=True)
sc=wb.create_sheet('Schedule')
for c,h in enumerate(['ID','Task','Predecessors','Te (days)','Start (levelled)','Finish (levelled)','On critical path?','Variance','Slack (days)'],1): put(sc,1,c,h,head=True)
for r,i in enumerate(sorted(IDS,key=lambda x:(S[x],x)),2):
    put(sc,r,1,i); put(sc,r,2,W[i][1]); put(sc,r,3,', '.join(PRED[i]) or '-')
    put(sc,r,4,f'=INDEX(PERT!$G$2:$G$26,MATCH(A{r},PERT!$A$2:$A$26,0))','0.0'); put(sc,r,5,dstart(i),'dd mmm yyyy'); put(sc,r,6,dfinish(i),'dd mmm yyyy')
    put(sc,r,7,'Yes' if i in CRIT else 'No'); put(sc,r,8,f'=INDEX(PERT!$I$2:$I$26,MATCH(A{r},PERT!$A$2:$A$26,0))','0.00'); put(sc,r,9,round(SLACK[i],1),'0.0')
for r,(lab,fm,f) in enumerate([('Critical path length (days)','=SUMIF(G2:G26,"Yes",D2:D26)','0.0'),('Critical path standard deviation (days)','=SQRT(SUMIF(G2:G26,"Yes",H2:H26))','0.0'),('One-person duration (days) = sum of Te','=SUM(D2:D26)','0.0')],28):
    put(sc,r,2,lab,bold=True); put(sc,r,4,fm,f,bold=True)
put(sc,32,1,'Dates, critical flags and slack are values computed from the task network (finish-to-start links, one resource, earliest-start levelling, Monday to Friday, no holidays). Te is a formula.')
for sh,ws_ in [(sz,[48,14]),(co,[48,16]),(pt,[8,38,8,9,9,9,10,11,10,9,11,3,8,38,16]),(sc,[8,38,22,10,16,16,14,10,10])]:
    for i,w in enumerate(ws_,1): sh.column_dimensions[L(i)].width=w
wb.save(f'{OUT}/exp2-cocomo-pert.xlsx')
# The workbook holds formulas only; Excel or LibreOffice calculates them when it opens the file.
print('xlsx written (formulas calculate when opened in Excel or LibreOffice)')
with open(f'{OUT}/schedule-data.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['ID','Task','Predecessors','O','M','P','Te','Sigma','Start','Finish','Critical path','Slack (days)'])
    for i in sorted(IDS,key=lambda x:(S[x],x)): w.writerow([i,W[i][1],' '.join(PRED[i]),W[i][2],W[i][3],W[i][4],round(TE[i],2),round(SD[i],2),dstart(i),dfinish(i),'Yes' if i in CRIT else 'No',round(SLACK[i],2)])
# ---------- ProjectLibre import file (MS Project XML) ----------
def dur(d): h=d*8; return 'PT%dH%dM0S'%(int(h),round((h-int(h))*60))
T=[];uid=[0]
def add(**k): uid[0]+=1; k['uid']=uid[0]; T.append(k); return uid[0]
U={}
for b,bn in BR.items():
    add(name=bn,outline=b,level=1,summary=1)
    for k,kn in L2.items():
        if k[0]!=b: continue
        add(name=kn,outline=k,level=2,summary=1)
        for i in IDS:
            if i.startswith(k+'.'): U[i]=add(name=W[i][1],outline=i,level=3,summary=0,dur=TE[i],id=i)
add(name='Milestones (not part of the WBS)',outline='7',level=1,summary=1)
MU={}
for n,(m,nm,pr) in enumerate(MS,1): MU[m]=add(name=nm,outline=f'7.{n}',level=2,summary=0,dur=0,ms=1,id=m)
for k,dd in SPR: MU[f'S{k}']=add(name=f'Sprint {k} review',outline=f'7.{5+k}',level=2,summary=0,dur=0,ms=1,id=f'S{k}',cdate=dd.isoformat()+'T17:00:00')
PM={**{i:PRED[i] for i in IDS},**{m[0]:m[2] for m in MS},**{f'S{k}':[] for k,_ in SPR}}
allu={**U,**MU}
x=['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>','<Project xmlns="http://schemas.microsoft.com/project"><SaveVersion>14</SaveVersion><Name>Blood Donor Network</Name><Title>Blood Donor Network</Title><Author>Naman Jain</Author>',
f'<ScheduleFromStart>1</ScheduleFromStart><StartDate>{START.isoformat()}T08:00:00</StartDate><DefaultStartTime>08:00:00</DefaultStartTime><MinutesPerDay>480</MinutesPerDay><MinutesPerWeek>2400</MinutesPerWeek><DaysPerMonth>21</DaysPerMonth><CalendarUID>1</CalendarUID><DurationFormat>7</DurationFormat>',
'<Calendars><Calendar><UID>1</UID><Name>Standard</Name><IsBaseCalendar>1</IsBaseCalendar><WeekDays><WeekDay><DayType>1</DayType><DayWorking>0</DayWorking></WeekDay>'+''.join(f'<WeekDay><DayType>{d}</DayType><DayWorking>1</DayWorking><WorkingTimes><WorkingTime><FromTime>08:00:00</FromTime><ToTime>12:00:00</ToTime></WorkingTime><WorkingTime><FromTime>13:00:00</FromTime><ToTime>17:00:00</ToTime></WorkingTime></WorkingTimes></WeekDay>' for d in range(2,7))+'<WeekDay><DayType>7</DayType><DayWorking>0</DayWorking></WeekDay></WeekDays></Calendar></Calendars>','<Tasks>']
for t in T:
    nm=(t.get('id','')+' ' if t.get('id') else '')+t['name']
    s=f'<Task><UID>{t["uid"]}</UID><ID>{t["uid"]}</ID><Name>{escape(nm)}</Name><OutlineNumber>{t["outline"]}</OutlineNumber><OutlineLevel>{t["level"]}</OutlineLevel><Summary>{t["summary"]}</Summary>'
    if not t['summary']:
        s+=f'<Type>0</Type><Milestone>{t.get("ms",0)}</Milestone><Duration>{dur(t["dur"])}</Duration><DurationFormat>7</DurationFormat><ConstraintType>{4 if t.get("cdate") else 0}</ConstraintType>'+(f'<ConstraintDate>{t["cdate"]}</ConstraintDate>' if t.get('cdate') else '')
        for p in PM[t['id']]: s+=f'<PredecessorLink><PredecessorUID>{allu[p]}</PredecessorUID><Type>1</Type><LinkLag>0</LinkLag><LagFormat>7</LagFormat></PredecessorLink>'
    x.append(s+'</Task>')
x+=['</Tasks><Resources><Resource><UID>1</UID><ID>1</ID><Name>Naman Jain</Name><Type>1</Type><MaxUnits>1</MaxUnits><CalendarUID>1</CalendarUID></Resource></Resources><Assignments>']
for n,i in enumerate(IDS,1): x.append(f'<Assignment><UID>{n}</UID><TaskUID>{U[i]}</TaskUID><ResourceUID>1</ResourceUID><Units>1</Units></Assignment>')
x.append('</Assignments></Project>')
open(f'{OUT}/exp2-projectlibre-import.xml','w').write(''.join(x))
import xml.dom.minidom as md_; md_.parse(f'{OUT}/exp2-projectlibre-import.xml'); print('xml well-formed',len(T),'tasks')
# ---------- dictionary files ----------
with open(f'{OUT}/wbs-dictionary.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['ID','Work package','Description','Deliverable','Owner','Acceptance criterion'])
    for d in DICT: w.writerow([d[0],d[1],d[2],d[3],d[4],d[5]])
# ---------- report content ----------
B=[]
H1=lambda t:B.append(('h1',t)); H2=lambda t:B.append(('h2',t)); H3=lambda t:B.append(('h3',t))
P=lambda t:B.append(('p',t)); UL=lambda l:B.append(('ul',l)); OL=lambda l:B.append(('ol',l))
T_=lambda cap,rows,w:B.append(('table',cap,rows,w)); IMG=lambda cap,path,wmm=170:B.append(('img',cap,path,wmm))
H1('1. Experiment number, title and date')
P('Experiment 2: Work breakdown structure and estimation. Date: 16 December 2026.')
H1('2. Aim')
P('To decompose the Blood Donor Network project into a work breakdown structure in four ways (process, product, geographic and role based), to estimate effort, duration, staffing and cost, and to produce a schedule with dependencies, milestones and a critical path.')
H1('3. Tools used (with versions)')
T_('Tools',[['Tool','Purpose','Version used'],['Python (matplotlib) and Graphviz','Gantt chart, network diagram, resource histogram','____________'],['draw.io','WBS trees','____________'],['LibreOffice Calc or Excel','COCOMO and PERT sheet','____________'],['LibreOffice Writer, MS Word or Google Docs','Report','____________'],['ProjectLibre','Project plan (.pod files)','1.9.8'],['Git and GitHub','Repository','____________']],[70,60,40])
H1('4. Brief theory')
P('A work breakdown structure splits the whole scope into smaller deliverables until each piece, called a work package, can be estimated, given to one owner and finished in about 8 to 80 hours. The <b>100% rule</b> says the children of a node together cover all of its work and nothing extra, so nothing is forgotten and nothing is counted twice.')
P('The same work can be grouped in four ways. A <b>product</b> view follows the parts of the system, a <b>process</b> view follows life-cycle phases, a <b>geographic</b> view follows where the work is done, and a <b>role</b> view follows who is responsible. The packages are identical; only the grouping changes.')
P('<b>Basic COCOMO</b> (organic mode) estimates the whole project from its size in thousands of lines of code: effort E = 2.4 × KLOC<super>1.05</super> person-months, duration D = 2.5 × E<super>0.38</super> months, and average staff = E ÷ D. <b>Three-point (PERT) estimation</b> handles single tasks: with optimistic O, most likely M and pessimistic P durations, the expected time is Te = (O + 4M + P) ÷ 6 and the uncertainty is σ = (P − O) ÷ 6. The <b>critical path</b> is the longest chain of dependent tasks; any delay on it delays the project.')
H1('5. Procedure followed, including deviations')
OL(['Took the main deliverables from the Experiment 1 backlog.','Built the product-based WBS, three levels deep, with 25 work packages, and checked the 100% rule.','Rearranged the same 25 packages into process, geographic and role views.','Wrote dictionary entries for 8 work packages.','Estimated size in KLOC and applied basic COCOMO.','Gave O, M and P for every package and calculated Te and σ in a spreadsheet.','Linked the tasks with finish-to-start dependencies, added milestones, and worked out the critical path and a one-person levelled schedule.','Drew the Gantt chart, network diagram and resource histogram from the same task data, and prepared a ProjectLibre plan (two .pod files).'])
P('<b>Deviations from the lab sheet:</b>')
UL(['The project is done by one student, so the role view and the resource assignment use one person who holds every role.','The geographic view assumes one person working from two places (Vellore and Chennai) plus the cloud. This split is an assumption, not a real team.','Sprint review milestones are fixed to every Friday of the one-week sprints. Five extra module-complete milestones are tied to task completion.','The charts in this report were drawn by script, not in ProjectLibre. The same tasks were then imported into ProjectLibre 1.9.8 and saved as two .pod files: the critical path plan and the one-person schedule. They have no module headings, because headings made it drop a link.','Durations assume one person working 8 productive hours a day, Monday to Friday, with no holidays, starting Monday 21 December 2026. At 4 hours a day the schedule would take about twice as long.'])
H1('6. Outputs')
H2('6.1 Main deliverables')
T_('Main deliverables taken from the Experiment 1 backlog',[['Branch','Deliverable','Backlog stories'],['1 Donor management','Registration, consent, availability, history','US01, US02, US12'],['2 Blood requests','Raising, answering, tracking and closing requests','US05, US07, US08, US10'],['3 Matching and alerts','Compatibility, distance ranking, SMS alerts','US05, US06, US09'],['4 Hospital and blood bank administration','Donor and hospital verification, donations, stock','US03, US04, US11'],['5 Platform','Database, security, testing, deployment','Supports all stories'],['6 Project management and documentation','Planning, requirements, design models, reviews','Supports all stories']],[60,75,35])
H2('6.2 Four WBS views')
P('Each view below contains the same 25 work packages exactly once; this was checked by script. Editable draw.io files for all four are in the repository folder.')
IMG('Product-based WBS (three levels, 25 work packages)',f'{OUT}/wbs-1-product.png')
IMG('Process-based WBS (work package IDs from the product view in square brackets)',f'{OUT}/wbs-2-process.png',150)
IMG('Geographic-based WBS',f'{OUT}/wbs-3-geographic.png',150)
IMG('Role-based WBS',f'{OUT}/wbs-4-role.png',150)
P('<b>100% rule check:</b> in the product view the six branches cover donor, request, matching, administration, platform and management work, and each level-2 group is the sum of its work packages. In the other three views the six phases, three locations and five roles each cover all 25 packages with no package repeated. The out-of-scope items from Experiment 1 (laboratory testing, patient records and payments) have no work package.')
H2('6.3 The same work packages in all four views')
rows=[['ID','Work package','Process phase','Location','Role','Te (days)']]+[[i,W[i][1],W[i][6],W[i][7],W[i][5],f1(TE[i])] for i in IDS]
T_('Cross-reference of the 25 work packages',rows,[14,54,32,22,32,16])
H2('6.4 WBS dictionary')
T_('WBS dictionary (8 of 25 work packages)',[['ID','Description','Deliverable','Owner','Acceptance criterion']]+[[d[0],d[2],d[3],d[4],d[5]] for d in DICT],[12,42,32,22,62])
H2('6.5 Size and COCOMO estimate')
T_('Size estimate (my own analogy-based assumption)',[['Module','KLOC']]+[[n,'%.1f'%k] for n,k in SIZE]+[['Total','%.1f'%KLOC]],[120,30])
P(f'Basic COCOMO in organic mode, with size {KLOC:.1f} KLOC:')
UL([f'Effort E = 2.4 × {KLOC:.1f}<super>1.05</super> ≈ <b>{E:.1f} person-months</b>',f'Duration D = 2.5 × {E:.1f}<super>0.38</super> ≈ <b>{DUR:.1f} months</b>',f'Average staff = {E:.1f} ÷ {DUR:.1f} ≈ <b>{STAFF:.1f} full-time people</b>'])
P(f'<b>Cost</b> = effort × monthly cost per person. I assume a notional Rs {RATE:,} per person-month, so cost = {E:.1f} × {RATE:,} ≈ <b>Rs {COST/100000:.1f} lakh</b>. This is an assumed figure for planning, not a real salary.')
H2('6.6 PERT estimates')
T_('Three-point estimates for the 25 work packages (days)',[['ID','Work package','O','M','P','Te','σ']]+[[i,W[i][1],str(W[i][2]),str(W[i][3]),str(W[i][4]),f1(TE[i]),'%.2f'%SD[i]] for i in IDS],[14,70,12,12,12,16,16])
bt=[['Branch','Te total (days)']]+[[f'{b} {n}',f1(sum(TE[i] for i in IDS if i[0]==b))] for b,n in BR.items()]+[['Total',f1(TOTAL)]]
T_('Expected effort by branch',bt,[110,40])
P(f'Total expected effort is {TOTAL:.1f} person-days, which is {TOTAL/DPM:.1f} person-months at {DPM} working days per month. COCOMO gives {E:.1f} person-months, so the two methods differ by {abs(1-TOTAL/DPM/E)*100:.0f}%. The two are not fully independent: I set the size after drafting the task estimates, so the match is a consistency check on my size assumption, not independent proof.')
H2('6.7 Schedule, critical path and resources')
P(f'The 25 tasks are linked with finish-to-start dependencies, five module-complete milestones are tied to the last task of each module, and a sprint review milestone of zero duration is fixed to every Friday ({NWEEKS} in total). The network gives a <b>critical path of {PL:.1f} days</b> through {len(CRIT)} tasks, with a standard deviation of {CP_SD:.1f} days.')
P('<b>Critical path:</b> '+' → '.join(CRIT)+'.')
rows=[['ID','Task','Predecessors','Te','Start','Finish','Critical']]
for i in sorted(IDS,key=lambda x:(S[x],x)): rows.append([i,W[i][1],', '.join(PRED[i]) or '-',f1(TE[i]),d2(dstart(i)),d2(dfinish(i)),'Yes' if i in CRIT else ''])
for m,nm,pr in MS: rows.append([m,nm,', '.join(pr),'0',d2(wd(MSS[m])),d2(wd(MSS[m])),''])
rows.append([f'S1 to S{NWEEKS}','Sprint review (weekly milestone)','-','0',d2(SPR[0][1]),d2(SPR[-1][1]),''])
T_('Task list with the one-person (levelled) schedule; sprint reviews are shown as one row',rows,[11,52,25,10,24,24,14])
IMG('Gantt chart of the one-person schedule',f'{OUT}/gantt-chart.png')
IMG('Network diagram: red tasks and links are the critical path, dashed links go to milestones',f'{OUT}/network-diagram.png',165)
IMG('Resource histogram before and after levelling',f'{OUT}/resource-histogram.png',150)
P(f'<b>What the resource check shows:</b> if every task starts as early as its dependencies allow, up to six tasks overlap, which is 600% of one person. After levelling, one task runs at a time. The cost of levelling is time: the project takes <b>{LEVELED:.0f} working days (about {LEVELED/5:.0f} weeks)</b> for one person, finishing on <b>{d2(dfinish(max(F,key=F.get)))}</b>, against {PL:.0f} days along the critical path. Sprint planning and board upkeep is entered as one task at the start for simplicity, although in practice it recurs every sprint. The critical path is therefore a lower bound; with one person the real duration is the sum of all task times.')
sc_=[i for i in IDS if STORY.get(i) in('US08','US09','US10','US11','US12')]
P('<b>Baseline:</b> the schedule in the task list above is the baseline, saved as exp2-one-person-schedule.pod. The 96-day critical path is in exp2-critical-path.pod, with sprint reviews up to 30 April 2027 only. Both have the same tasks, links and resource.')
H1('7. Consistency check against earlier experiments')
T_('Backlog stories from Experiment 1 mapped to work packages',[['Story','Work packages']]+[[u,', '.join(i for i in IDS if STORY.get(i)==u)] for u in ['US%02d'%n for n in range(1,13)]],[30,140])
T_('Checks',[['Check','Result'],['All 12 backlog stories have at least one work package','Yes, see table above'],['Scope matches Experiment 1','No testing laboratory, patient record or payment packages'],['Roles match Experiment 1','Product owner, Architect, Quality lead, Scrum master are kept; Developer and DevOps are added as the lab sheet lists them'],['Sprint length','One-week sprints are kept; a sprint review milestone falls on every Friday'],['Tool plan','Experiment 1 listed ProjectLibre; the plan is in two .pod files, charts are by script (see deviations). draw.io and a spreadsheet were used as planned'],['Same package IDs in all views','Yes, checked by script'],['COCOMO and PERT agree',f'{TOTAL/DPM:.1f} against {E:.1f} person-months']],[60,110])
P(f'<b>Finding:</b> one person needs about {LEVELED/5:.0f} weeks for the full scope, which is longer than one semester, and that assumes full 8-hour days. The packages tied only to Should and Could stories ({", ".join(sc_)}) total {f1(sum(TE[i] for i in sc_))} days and are the first to defer.')
H1('8. Result')
P(f'The Blood Donor Network project was broken into 25 work packages and viewed in four WBS forms with the 100% rule satisfied. Basic COCOMO for {KLOC:.1f} KLOC gives {E:.1f} person-months, {DUR:.1f} months and about Rs {COST/100000:.1f} lakh, and the PERT total of {TOTAL/DPM:.1f} person-months is close to it. The network has a {PL:.0f}-day critical path, and levelling for one person gives a {LEVELED/5:.0f}-week schedule from 21 December 2026.')
H1('9. Repository link and tag')
P('Repository: ______________________________________')
P('Folder: docs/exp2-wbs/ · Tag: exp2-final')
H1('10. AI-use declaration')
P('Claude (AI assistant) helped in procedure and report drafting.')
B.append(('page',))
H1('Appendix A: Formulas used')
T_('Formulas in the calculation sheet',[['Quantity','Formula'],['Effort E','= 2.4 × KLOC^1.05'],['Duration D','= 2.5 × E^0.38'],['Average staff','= E ÷ D'],['Cost','= E × cost per person-month'],['Expected time Te','= (O + 4M + P) ÷ 6'],['Standard deviation σ','= (P − O) ÷ 6'],['Critical path σ','= square root of the sum of σ² on the critical path'],['Work package size check','Te × 8 hours must be between 8 and 80']],[60,110])
H1('Appendix B: Viva questions and answers')
for q,a in [('State the 100% rule. Why does it matter?','The children of every node together cover all of the node\'s work and nothing more. It stops work being forgotten or counted twice, so estimates add up to the real total.'),
('What makes a good work package?','It has one owner, one clear deliverable, an acceptance test, and takes about 8 to 80 hours, so it can be estimated and tracked.'),
('When would a geographic WBS be more useful than a product WBS?','When teams in different places do the work, for example offshore or distributed teams, so that each site\'s workload, time zone and hand-offs are visible.'),
('What are the three modes of COCOMO and how do they differ?','Organic suits small teams on familiar problems; semi-detached suits mixed experience and medium size; embedded suits tight hardware or regulatory constraints. The constants grow from organic to embedded, so the same size needs more effort.'),
('Why does PERT weight the most likely value by 4?','The most likely value is the best single guess, so it gets the largest share. The weights 1, 4 and 1 total 6 and approximate the mean of a skewed distribution.'),
('What is the critical path, and what happens if a task on it slips?','It is the longest chain of dependent tasks and sets the shortest project duration. A slip of one day on it delays the whole project by one day, unless later tasks are shortened.'),
('What is the difference between effort and duration?','Effort is the work content, in person-days or person-months. Duration is the elapsed calendar time. Two people can halve duration for the same effort, in theory.'),
('Why is your levelled schedule longer than your critical path?','The critical path assumes tasks run in parallel. With one person they run one at a time, so the duration is the sum of all task times.'),
('Why do COCOMO and PERT give different effort?',f'COCOMO works from size using general constants; PERT sums my own task estimates. They differ by {abs(1-TOTAL/DPM/E)*100:.0f}%, which is a useful consistency check rather than an error. They are not fully independent, because I set the size with my task estimates in view.')]:
    H3(q); P(a)
if __name__=='__main__':
    import pickle; pickle.dump(B,open(os.path.join(HERE,'blocks.pkl'),'wb')); print('blocks',len(B))
