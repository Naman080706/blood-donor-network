"""Run INSIDE MySQL Workbench 8.0 (headless):
   LANG=C.UTF-8 xvfb-run -a mysql-workbench --force-sw-render --run-script=make_mwb.py --quit-when-done
Imports blood_donor_network_full.sql, puts all tables on one crow's-foot diagram and saves the .mwb."""
import grt, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
log = open(os.path.join(HERE, 'make_mwb.log'), 'w')
def w(s): log.write(str(s) + '\n'); log.flush()
grt.modules.Workbench.newDocument()
doc = grt.root.wb.doc; model = doc.physicalModels[0]; cat = model.catalog
sql = open(os.path.join(OUT, 'blood_donor_network_full.sql'), encoding='utf-8').read()
w('parse -> %s' % grt.modules.MysqlSqlFacade.parseSqlScriptString(cat, sql))
for s in list(cat.schemata):
    if s.name != 'blood_donor_network': cat.schemata.remove(s)
model.name = 'Blood Donor Network'
r = grt.modules.WbModel.createDiagramWithCatalog(model, cat)
w('diagram -> %s' % r)
w('diagrams: %d' % len(model.diagrams))
d = model.diagrams[0]; d.name = 'Blood Donor Network - EER'
w('figures: %d connections: %d' % (len(d.figures), len(d.connections)))
for f in d.figures: w('  %s at %.0f,%.0f size %.0f x %.0f' % (f.name, f.left, f.top, f.width, f.height))
sch = cat.schemata[0]
w('tables %d, fks %d, triggers %d' % (len(sch.tables), sum(len(t.foreignKeys) for t in sch.tables), sum(len(t.triggers) for t in sch.tables)))
path = os.path.join(OUT, 'blood_donor_network.mwb')
grt.root.wb.docPath = path
w('docPath set: %s' % grt.root.wb.docPath)
w('save -> %s' % grt.modules.Workbench.saveModel())
w('exists %s' % os.path.exists(path))
