import shutil
exec(open('build3.py').read())
R='/home/claude/out/blood-donor-network'
open(R+'/docs/exp1-process-model.md','w').write(md(B,TITLE).replace('\n# ','\n# ').replace('Registration number: ______','Registration number: 24BKT0140').replace('# '+TITLE+'\n\n','# '+TITLE+'\n\nName: Naman Jain · Registration number: 24BKT0140\n\n',1))
shutil.copy('tmp.pdf',R+'/docs/exp1-process-model.pdf')
p=R+'/README.md'; s=open(p).read().replace('Member 1 (anonymous).','Naman Jain (24BKT0140).'); open(p,'w').write(s)
