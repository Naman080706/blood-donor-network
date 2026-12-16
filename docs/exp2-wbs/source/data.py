import math, datetime as dt
# (id, name, O, M, P, owner role, process phase, location)
WP=[
('1.1.1','Registration form and validation',3,5,8,'Developer','Implementation','Chennai'),
('1.1.2','Consent records',2,3,6,'Developer','Implementation','Vellore'),
('1.2.1','Availability and location update',3,5,9,'Developer','Implementation','Chennai'),
('1.2.2','Donation history view',2,3,5,'Developer','Implementation','Chennai'),
('2.1.1','Raise blood request',4,6,11,'Developer','Implementation','Chennai'),
('2.1.2','Accept or decline response',3,5,9,'Developer','Implementation','Chennai'),
('2.2.1','Response tracking',3,5,9,'Developer','Implementation','Chennai'),
('2.2.2','Close fulfilled request',1,2,4,'Developer','Implementation','Chennai'),
('3.1.1','Blood group compatibility rules',4,6,11,'Developer','Implementation','Vellore'),
('3.1.2','Distance ranking',5,8,15,'Architect','Implementation','Vellore'),
('3.2.1','SMS gateway integration',4,7,13,'Developer','Implementation','Vellore'),
('3.2.2','Delivery status and retry',3,5,9,'Developer','Implementation','Vellore'),
('4.1.1','Donor verification',2,4,7,'Developer','Implementation','Chennai'),
('4.1.2','Hospital account approval',2,4,7,'Developer','Implementation','Chennai'),
('4.2.1','Record donation',3,5,8,'Developer','Implementation','Vellore'),
('4.2.2','Update blood stock',3,5,9,'Developer','Implementation','Vellore'),
('5.1.1','Database schema',3,5,8,'Architect','Design','Vellore'),
('5.1.2','Authentication and roles',4,6,12,'Developer','Implementation','Vellore'),
('5.1.3','Access control and privacy',3,5,9,'Architect','Design','Vellore'),
('5.2.1','Testing',6,9,14,'Quality lead','Testing','Cloud'),
('5.2.2','Deployment and CI',3,5,9,'Scrum master and DevOps','Deployment','Cloud'),
('6.1.1','Sprint planning and board upkeep',4,6,10,'Scrum master and DevOps','Project management','Vellore'),
('6.1.2','Requirements and backlog',4,6,9,'Product owner','Requirements','Vellore'),
('6.2.1','Design models and diagrams',5,8,13,'Architect','Design','Vellore'),
('6.2.2','Diagram review and consistency checks',3,5,8,'Quality lead','Testing','Vellore'),
]
IDS=[w[0] for w in WP]; W={w[0]:w for w in WP}
BR={'1':'Donor management','2':'Blood requests','3':'Matching and alerts','4':'Hospital and blood bank administration','5':'Platform','6':'Project management and documentation'}
L2={'1.1':'Registration and consent','1.2':'Availability and history','2.1':'Request handling','2.2':'Request tracking','3.1':'Matching','3.2':'SMS alerts','4.1':'Verification','4.2':'Donations and stock','5.1':'Foundation','5.2':'Release','6.1':'Planning','6.2':'Documentation'}
PRED={'6.1.1':[],'6.1.2':['6.1.1'],'6.2.1':['6.1.2'],'5.1.1':['6.1.2'],'5.1.2':['5.1.1'],'5.1.3':['5.1.2'],
'1.1.1':['5.1.2','6.2.1'],'1.1.2':['1.1.1','5.1.3'],'1.2.1':['1.1.1'],'1.2.2':['1.2.1'],'4.1.1':['1.1.1'],'4.1.2':['5.1.2'],
'2.1.1':['4.1.2'],'3.1.1':['2.1.1','1.2.1'],'3.1.2':['3.1.1'],'3.2.1':['3.1.2'],'3.2.2':['3.2.1'],'2.1.2':['3.2.1'],
'2.2.1':['2.1.2'],'2.2.2':['2.2.1'],'4.2.1':['4.1.1','2.2.2'],'4.2.2':['4.2.1'],
'5.2.1':['1.1.2','1.2.2','3.2.2','2.2.2','4.2.2','4.1.2'],'5.2.2':['5.2.1'],'6.2.2':['6.2.1','5.2.1']}
MS=[('M1','Module complete: foundation ready',['5.1.3','6.2.1']),
('M2','Module complete: donor module',['1.1.2','1.2.2']),
('M3','Module complete: requests, matching and alerts',['2.2.2','3.2.2']),
('M4','Module complete: hospital and blood bank administration',['4.2.2','4.1.2']),
('M5','Release review',['5.2.2','6.2.2'])]
STORY={'1.1.1':'US01','1.1.2':'US01','1.2.1':'US02','4.1.1':'US03','4.1.2':'US04','2.1.1':'US05','3.2.1':'US05','3.1.1':'US06','3.1.2':'US06','2.1.2':'US07','2.2.1':'US08','3.2.2':'US09','2.2.2':'US10','4.2.1':'US11','4.2.2':'US11','1.2.2':'US12'}
DAY=8; DPM=21; START=dt.date(2026,12,21)
def te(w): return (w[2]+4*w[3]+w[4])/6
def sd(w): return (w[4]-w[2])/6
TE={w[0]:te(w) for w in WP}; SD={w[0]:sd(w) for w in WP}
for i,t in TE.items(): assert 8<=t*DAY<=80,(i,t*DAY)
assert set(PRED)==set(IDS)
# CPM
order=[]; seen=set()
def visit(i):
    if i in seen: return
    for p in PRED[i]: visit(p)
    seen.add(i); order.append(i)
for i in IDS: visit(i)
ES={};EF={}
for i in order:
    ES[i]=max([EF[p] for p in PRED[i]],default=0); EF[i]=ES[i]+TE[i]
PL=max(EF.values())
SUCC={i:[j for j in IDS if i in PRED[j]] for i in IDS}
LF={};LS={}
for i in reversed(order):
    LF[i]=min([LS[s] for s in SUCC[i]],default=PL); LS[i]=LF[i]-TE[i]
SLACK={i:LS[i]-ES[i] for i in IDS}
CRIT=[i for i in order if abs(SLACK[i])<1e-9]
CP_VAR=sum(SD[i]**2 for i in CRIT); CP_SD=math.sqrt(CP_VAR)
# single-resource leveling
S={};F={};t=0.0;left=set(IDS)
while left:
    el=[i for i in left if all(p in F for p in PRED[i])]
    ready=[i for i in el if max([F[p] for p in PRED[i]],default=0)<=t+1e-9]
    if not ready:
        t=min(max(F[p] for p in PRED[i]) if PRED[i] else 0 for i in el); continue
    i=min(ready,key=lambda x:(ES[x],LS[x],x)); S[i]=t; F[i]=t+TE[i]; t=F[i]; left.discard(i)
MSS={m[0]:max(F[p] for p in m[2]) for m in MS}
TOTAL=sum(TE.values()); LEVELED=max(F.values())
NWEEKS=math.ceil(LEVELED/5-1e-9)
SPR=[(k,START+dt.timedelta(days=7*(k-1)+4)) for k in range(1,NWEEKS+1)]
def wd(n):  # date of working day index n (0-based)
    d=START; k=int(math.floor(n+1e-9))
    wk,r=divmod(k,5); return START+dt.timedelta(days=wk*7+r)
def cal(x): wk,r=divmod(x,5); return wk*7+r   # continuous working-day -> calendar-day offset
def dstart(i): return wd(S[i])
def dfinish(i): return wd(max(F[i]-1e-6,S[i]))
# COCOMO
SIZE=[('Donor management',0.6),('Blood requests',0.6),('Matching and alerts',0.7),('Hospital and blood bank administration',0.5),('Platform (authentication, database, access control)',0.6)]
KLOC=sum(s for _,s in SIZE); A,B_,C,D_=2.4,1.05,2.5,0.38
E=A*KLOC**B_; DUR=C*E**D_; STAFF=E/DUR; RATE=50000; COST=E*RATE
if __name__=='__main__':
    print('sumTe',round(TOTAL,1),'PM',round(TOTAL/DPM,2),'COCOMO E',round(E,2),'D',round(DUR,2),'staff',round(STAFF,2),'cost',round(COST))
    print('logical CP',round(PL,1),CRIT,'sd',round(CP_SD,2)); print('leveled',round(LEVELED,1),'finish',dfinish(max(F,key=F.get)))
    print({k:round(v,1) for k,v in MSS.items()})
