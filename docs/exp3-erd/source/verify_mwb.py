"""Run inside Workbench: reopen the saved .mwb and report what it contains (writes verify_mwb.log)."""
import grt, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
log = open(os.path.join(HERE, 'verify_mwb.log'), 'w')
def w(s): log.write(str(s) + '\n'); log.flush()
r = grt.modules.Workbench.openModel(os.path.join(OUT, 'blood_donor_network.mwb')); w('open -> %s' % r)
m = grt.root.wb.doc.physicalModels[0]; s = m.catalog.schemata
w('schemata: %s' % [x.name for x in s]); sc = [x for x in s if x.name == 'blood_donor_network'][0]
w('tables: %d  columns: %d' % (len(sc.tables), sum(len(t.columns) for t in sc.tables)))
w('foreign keys: %d  triggers: %d' % (sum(len(t.foreignKeys) for t in sc.tables), sum(len(t.triggers) for t in sc.tables)))
d = m.diagrams[0]; w('diagram: %s figures=%d connections=%d notation=%s' % (d.name, len(d.figures), len(d.connections), m.connectionNotation))
w('request_match unique idx: %s' % [i.name for i in sc.tables[[t.name for t in sc.tables].index('request_match')].indices if i.indexType == 'UNIQUE'])
w('checks sample: %s' % [t.name for t in sc.tables if t.name == 'donor'][0])
w('DONE')
