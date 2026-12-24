"""Report content (record format sections 1-10 + appendices) -> blocks.pkl.  Then run render_report.py."""
import os, pickle, re
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(os.path.join(HERE, '..'))
def rd(p): return open(os.path.join(OUT, p)).read()
def between(text, start, end):
    i = text.index(start); j = text.index(end, i); return text[i:j].rstrip()
schema = rd('sql/01_schema.sql'); queries = rd('sql/03_queries.sql'); qres = rd('outputs/query-results.txt'); tests = rd('outputs/rule-tests.txt')
counts = [l.split('|') for l in rd('outputs/row-counts.txt').split()]
B = []
def add(*a): B.append(a)
H1 = lambda t: add('h1', t); H2 = lambda t: add('h2', t); P = lambda t: add('p', t)
def T(cap, rows, widths): add('table', cap, rows, widths)

# ------------------------------------------------------------------ 1
H1('1. Experiment number, title and date')
T('Experiment details', [['Item', 'Value'],
  ['Experiment number', '3'],
  ['Title', 'Requirement modelling using an entity relationship diagram (structural modelling)'],
  ['Lab session', 'Session 4 (2 hours), scheduled for 19 Dec 2026'],
  ['Report prepared on', '23 Dec 2026'],
  ['Project', 'Blood Donor Network (selected in Experiment 1; process model Scrum, work breakdown in Experiment 2)']], [45, 125])
# ------------------------------------------------------------------ 2
H1('2. Aim')
P('To model the data requirements of the Blood Donor Network as an entity relationship diagram, normalise the model to third normal form (3NF), and turn it into a working MySQL schema that is loaded with sample data and tested with a real join query.')
# ------------------------------------------------------------------ 3
H1('3. Tools used')
T('Tools and versions', [['Tool', 'Used for', 'Version'],
  ['MySQL Server', 'Running the schema, the sample data, the join query and the business-rule tests (all output in this report comes from it)', '8.0.46 (Ubuntu package 8.0.46-0ubuntu0.24.04.6)'],
  ['MySQL Workbench Community', 'Importing the script, building the EER diagram and saving the .mwb model (run headless on a virtual display)', '8.0.46 CE (Linux, Ubuntu 24.04 package)'],
  ['draw.io (diagrams.net)', 'Opening and editing the two .drawio diagrams', '(fill in your version)'],
  ['Python with rsvg-convert', 'Generating both diagrams, the consistency check and this report from source files', 'Python 3.13.18, rsvg-convert 2.58.0'],
  ['Git and GitHub', 'Version control and submission', '(fill in)']], [42, 88, 40])
# ------------------------------------------------------------------ 4
H1('4. Brief theory')
P('An <b>entity</b> is a thing the system must remember, such as a donor or a hospital. A <b>weak entity</b> cannot be identified by its own attributes alone: it needs the key of an owner entity plus a partial key of its own. Attributes describe an entity. They can be simple, composite (an address made of street, city and pincode), multivalued (several phone numbers) or derived (age, which can be worked out from the date of birth). A <b>primary key</b> is the attribute, or set of attributes, that identifies one row.')
P('A <b>relationship</b> connects entities. Its <b>cardinality</b> says how many instances can be linked (1:1, 1:N or M:N) and its <b>participation</b> says whether every instance must take part (total) or only some (partial). A relational database cannot store an M:N relationship directly, so it becomes an associative table that holds one foreign key to each side. A one-to-many relationship is stored as a foreign key on the "many" side.')
P('<b>Normalisation</b> removes redundancy so that each fact is stored once. 1NF needs atomic values and no repeating groups. 2NF removes attributes that depend on only part of a composite key. 3NF removes attributes that depend on another non-key attribute (a transitive dependency). The <b>conceptual</b> model shows what the business needs and ignores the database product, the <b>logical</b> model adds keys, tables and normalisation, and the <b>physical</b> model adds product-specific types, indexes and constraints.')
# ------------------------------------------------------------------ 5
H1('5. Procedure')
add('ol', [
 'Took the twelve user stories of the Experiment 1 backlog (US01 to US12), underlined the nouns and decided for each one whether it is an entity, an attribute or neither (Table 3).',
 'Listed the attributes of every entity, chose primary keys and marked composite, multivalued and derived attributes (Table 4).',
 'Found the relationships from the verbs in the stories and decided cardinality and participation (Table 5).',
 'Drew the conceptual ERD in Chen notation (Figure 1).',
 'Checked 1NF, 2NF and 3NF table by table (Table 6) and removed the three violations found in the first draft.',
 'Wrote the MySQL 8 schema with data types, primary keys, NOT NULL, unique keys, foreign keys, check constraints and two triggers (file <b>01_schema.sql</b>).',
 'Ran the script on a MySQL 8.0.46 server. Read the finished structure back from the database (information_schema) and drew the logical crow\'s-foot ERD from it (Figure 2). Opened the saved Workbench model and forward engineered it into an empty database (Section 6.11).',
 'Inserted sample data (at least five rows in every table, file <b>02_sample_data.sql</b>) and ran the join query (Section 6.8).',
 'Tried to break seven business rules on purpose and recorded what MySQL answered (Table 8).',
 'Collected all files in <b>docs/exp3-erd/</b> for the commit and the tag <b>exp3-final</b> (Section 9).'])
H2('Deviations from the lab sheet')
add('ul', [
 '<b>The diagrams were generated by script, not drawn by hand.</b> The Chen ERD comes from <b>build_chen.py</b> and the crow\'s-foot ERD from <b>build_crow.py</b>. Both write .drawio files that open and edit normally in draw.io. I checked their structure with a script (all ids unique, every connector joined at both ends: 99 shapes and 71 lines in the Chen file, 76 shapes and 10 lines in the crow\'s-foot file), but the draw.io program could not be installed here, so I never saw them rendered in draw.io. Open them once to confirm they look right; the .png and .svg files show what they should look like.',
 '<b>The logical ERD exists twice:</b> as a draw.io crow\'s-foot diagram (Figure 2, generated from the live database) and as a MySQL Workbench EER diagram inside <b>blood_donor_network.mwb</b> (Figures 3 and 4).',
 '<b>The .mwb model was produced by script, not by clicking.</b> A script run inside MySQL Workbench 8.0.46 imported <b>blood_donor_network_full.sql</b> with Workbench\'s own SQL parser (the one behind File, Import, Reverse Engineer MySQL Create Script), placed all tables on one diagram and saved the file. I reopened the saved file in a fresh Workbench session and counted its contents: 9 tables, 65 columns, 10 foreign keys, 2 triggers, one crow\'s-foot diagram with 9 tables and 10 relationships. The table positions are Workbench\'s automatic layout, so you may want to tidy them.',
 '<b>Forward Engineer was run</b> from that model into an empty MySQL 8.0.46 server (Section 6.11). One difference was found and handled: Workbench 8.0 cannot store CHECK constraints, so the generated script lacks all ten. They are restored with sql/05_add_check_constraints_after_forward_engineer.sql.',
 '<b>The schema was written as SQL first</b>, then brought into Workbench, instead of drawing the tables in Workbench and forward engineering. The result is the same database.',
 'The sample people, hospitals, phone numbers and e-mail addresses are made up.'])
# ------------------------------------------------------------------ 6
H1('6. Outputs')
H2('6.1 Candidate entities from the backlog')
T('Nouns found in the Experiment 1 backlog and what was decided', [['Noun', 'Decision', 'Reason'],
 ['donor', 'Entity DONOR', 'Has its own identity and many attributes (US01 to US03).'],
 ['hospital', 'Entity HOSPITAL', 'Registers, is approved and raises requests (US04, US05).'],
 ['blood bank', 'Entity BLOOD_BANK', 'Verifies donors, approves hospitals, records donations and holds stock (US03, US04, US11).'],
 ['blood request', 'Entity BLOOD_REQUEST', 'Raised, tracked and closed over time (US05, US08, US10).'],
 ['match / response', 'Associative entity MATCH', 'A donor and a request meet many times over; the answer (accept or decline) belongs to the pair, not to either side (US06, US07).'],
 ['SMS and delivery status', 'Weak entity SMS_ALERT', 'Only meaningful for one match; several attempts per match (US09).'],
 ['donation', 'Entity DONATION', 'Event with a date and volume (US11, US12).'],
 ['stock', 'Weak entity BLOOD_STOCK', 'Identified by blood bank plus blood group (US11).'],
 ['blood group', 'Attribute (8 fixed values)', 'No attributes of its own, so an ENUM in donor, request and stock is enough.'],
 ['consent, availability, urgency, status', 'Attributes', 'Single facts about their entity.'],
 ['distance', 'Attribute of MATCH', 'Belongs to the donor and request pair; stored as a snapshot (see Section 6.6).'],
 ['donation history', 'Not an entity', 'A query over DONATION (US12).'],
 ['patient, payment, lab test', 'Rejected', 'Out of scope since Experiment 1.'],
 ['user account and password', 'Not modelled here', 'Authentication is a separate work package (5.1.2 in Experiment 2); this experiment models the business data only.']], [34, 44, 92])
H2('6.2 Entities, attributes and keys')
T('Conceptual entities with their attributes and keys (key attribute in bold)', [['Entity', 'Table', 'Attributes'],
 ['BLOOD_BANK', 'blood_bank', '<b>blood_bank_id</b>, name, license_no, city, phone, email'],
 ['HOSPITAL', 'hospital', '<b>hospital_id</b>, name, registration_no, address (street, city, pincode: composite), location (latitude, longitude), phone, approval_status, approved_at'],
 ['DONOR', 'donor, donor_phone', '<b>donor_id</b>, full_name, date_of_birth, age (derived), gender, email, phone (multivalued), blood_group, city, location (latitude, longitude), consent_given, consent_at, is_available, verification_status, verified_at'],
 ['BLOOD_REQUEST', 'blood_request', '<b>request_id</b>, blood_group, units_needed, urgency, status, created_at, closed_at'],
 ['MATCH (associative)', 'request_match', '<b>match_id</b>, distance_km, matched_at, response, responded_at'],
 ['SMS_ALERT (weak)', 'sms_alert', 'partial key <b>attempt_no</b>, status, sent_at, delivered_at, provider_ref'],
 ['DONATION', 'donation', '<b>donation_id</b>, donated_on, volume_ml'],
 ['BLOOD_STOCK (weak)', 'blood_stock', 'partial key <b>blood_group</b>, units_available, last_updated']], [34, 34, 102])
H2('6.3 Relationships')
T('Relationships, cardinality, participation and how each is stored', [['Relationship', 'Between', 'Cardinality', 'Participation', 'Stored as'],
 ['APPROVES', 'BLOOD_BANK, HOSPITAL', '1 : N', 'both partial (a new hospital has no approver yet)', 'hospital.approved_by (nullable FK)'],
 ['VERIFIES', 'BLOOD_BANK, DONOR', '1 : N', 'both partial', 'donor.verified_by (nullable FK)'],
 ['RAISES', 'HOSPITAL, BLOOD_REQUEST', '1 : N', 'request total', 'blood_request.hospital_id (NOT NULL FK)'],
 ['MATCH', 'BLOOD_REQUEST, DONOR', 'M : N', 'both partial', 'table request_match, UNIQUE (request_id, donor_id)'],
 ['SENT_FOR (identifying)', 'MATCH, SMS_ALERT', '1 : N', 'SMS_ALERT total', 'sms_alert PK (match_id, attempt_no)'],
 ['MAKES', 'DONOR, DONATION', '1 : N', 'donation total', 'donation.donor_id (NOT NULL FK)'],
 ['RECORDS', 'BLOOD_BANK, DONATION', '1 : N', 'donation total', 'donation.blood_bank_id (NOT NULL FK)'],
 ['HOLDS (identifying)', 'BLOOD_BANK, BLOOD_STOCK', '1 : N', 'BLOOD_STOCK total', 'blood_stock PK (blood_bank_id, blood_group)']], [30, 36, 20, 42, 42])
add('land', 'Conceptual ERD of the Blood Donor Network in Chen notation (file conceptual-erd-chen.drawio)', os.path.join(OUT, 'conceptual-erd-chen.png'))
H2('6.5 Logical ERD (crow\'s-foot notation)')
add('img', 'Logical ERD with all tables, columns, keys and relationships, read from the MySQL 8.0.46 database (file logical-erd-crowsfoot.drawio)', os.path.join(OUT, 'logical-erd-crowsfoot.png'), 165)
add('img', 'MySQL Workbench 8.0.46 with blood_donor_network.mwb open: the whole EER diagram at 50 percent zoom (screenshot of the model file, file workbench-eer-overview.png)', os.path.join(OUT, 'workbench-eer-overview.png'), 165)
add('img', 'The same Workbench diagram at 100 percent zoom: keys, data types and crow\'s-foot relationship ends (file workbench-eer-detail.png)', os.path.join(OUT, 'workbench-eer-detail.png'), 165)
H2('6.6 Normalisation note')
P('Each table was checked against the functional dependencies of the business. A <b>first draft</b> had three violations, shown below with the fix that produced the final design.')
add('ul', [
 '<b>1NF.</b> A donor can have several phone numbers. A column holding a list is not atomic, so the phones moved to <b>donor_phone (donor_id, phone)</b>. The address is stored as street, city and pincode, not as one text blob.',
 '<b>2NF.</b> The first draft of blood_stock was (blood_bank_id, blood_group, units_available, <i>blood_bank_name</i>). The key is (blood_bank_id, blood_group), but blood_bank_id alone already decides blood_bank_name, which is a partial dependency. The name was removed and stays only in blood_bank.',
 '<b>3NF.</b> The first draft of blood_request carried hospital_name and hospital_city. Here request_id decides hospital_id and hospital_id decides hospital_name, so hospital_name depends on the key only through another non-key attribute (a transitive dependency). Those columns moved to hospital, and blood_request keeps only the foreign key hospital_id.'])
T('Normal-form check of the final tables', [['Table', 'Primary key', 'Key determines', 'Result'],
 ['blood_bank', 'blood_bank_id', 'name, license_no, city, phone, email (license_no and email are also unique)', '3NF'],
 ['hospital', 'hospital_id', 'all other columns; approved_by decides who approved but no other column', '3NF'],
 ['donor', 'donor_id', 'all other columns (age is derived and not stored)', '3NF'],
 ['donor_phone', 'donor_id, phone', 'nothing else (key-only table)', '3NF'],
 ['blood_request', 'request_id', 'hospital_id, blood_group, units_needed, urgency, status, created_at, closed_at', '3NF'],
 ['request_match', 'match_id (and the unique pair request_id, donor_id)', 'distance_km, matched_at, response, responded_at', '3NF (see exception 1)'],
 ['sms_alert', 'match_id, attempt_no', 'status, sent_at, delivered_at, provider_ref; no column depends on match_id alone', '3NF'],
 ['donation', 'donation_id', 'donor_id, blood_bank_id, donated_on, volume_ml', '3NF'],
 ['blood_stock', 'blood_bank_id, blood_group', 'units_available, last_updated; no column depends on one key part alone', '3NF']], [28, 42, 72, 28])
P('<b>Deliberate exceptions</b>, kept on purpose and stated openly:')
add('ol', [
 '<b>request_match.distance_km</b> can be worked out from the latitude and longitude of the donor and the hospital, so strictly it is derivable. It is stored as a snapshot of the distance at the moment of matching, because the donor may move later and the ranking shown to the hospital must stay explainable. An audit query recomputes every stored distance with ST_Distance_Sphere and returned no differences above 0.05 km.',
 '<b>city and pincode</b> are stored together in hospital, and city is stored on donor next to the coordinates. In the real world a pincode mostly implies a locality, so a strict designer could add a pincode lookup table. Here the address is treated as text the user types for display, and no rule of the system depends on city, so no such dependency is declared.',
 '<b>blood_stock.units_available</b> is a maintained total, updated by the trigger when a donation is recorded. The model has no table for units issued to hospitals, so stock only goes up in this experiment. That gap is outside the 12 user stories and is noted as a limitation.'])
H2('6.7 SQL script, sample data and row counts')
P('The full script is in <b>sql/01_schema.sql</b> (schema and triggers) and <b>sql/02_sample_data.sql</b> (data); <b>blood_donor_network_full.sql</b> is both joined for a single run in Workbench. The listing shows the table that implements the M:N relationship and its business rule, and the two triggers.')
add('code', 'Excerpt of 01_schema.sql: the associative table request_match (rule: a donor is matched to a request at most once)', between(schema, 'CREATE TABLE request_match', 'ENGINE=InnoDB;') + 'ENGINE=InnoDB;')
add('code', 'Excerpt of 01_schema.sql: the two business-rule triggers on donation', between(schema, 'DELIMITER $$', 'DELIMITER ;') + '\nDELIMITER ;')
T('Rows loaded into each table (counted in MySQL after the load)', [['Table', 'Rows'], *[[a, b] for a, b in counts]], [90, 80])
P('The script was run twice on an empty server (once from the two files, once from the combined file). Both runs ended with the same row counts.')
H2('6.8 Join query and output')
P('<b>Question answered:</b> for every open blood request, which donors were matched, how far are they from the hospital, and what did each answer? (Stories US06, US07 and US08.)')
q1 = between(queries, '-- Q1', '-- Q2'); q1 = '\n'.join(l for l in q1.split('\n') if not l.startswith('--')).strip()
add('code', 'Join query joining four tables (blood_request, hospital, request_match, donor)', q1)
add('code', 'Output of the query on MySQL 8.0.46 (copied from outputs/query-results.txt)', '\n'.join(qres.split('\n')[:8]))
P('Request 1 needs two units of A+ blood. Aarav Mehta accepted, Vikram Singh declined and Sneha Reddy has not answered yet, so one unit is still missing. A second query in <b>03_queries.sql</b> counts this shortfall for every open request.')
H2('6.9 Business-rule tests')
P('Seven statements that must be rejected were run on the loaded database. All seven were rejected with the error shown, and no row changed.')
rule = {'T1': 'No double match (UNIQUE key)', 'T2': '90-day gap between donations (trigger)', 'T3': 'Consent is mandatory (CHECK)', 'T4': 'Request needs an existing hospital (foreign key)', 'T5': 'APPROVED hospital needs an approver (CHECK)', 'T6': 'An open request has no close time (CHECK)', 'T7': 'At most three SMS attempts (CHECK)'}
rows = [['Test', 'Rule being protected', 'MySQL response']]; cur = None
for l in tests.split('\n'):
    m = re.match(r'\| (T\d) (.*?)\s*\|$', l)
    if m: cur = (m.group(1), m.group(1) + ' ' + m.group(2))
    m = re.match(r'ERROR (\d+) \((\w+)\)[^:]*: (.*)', l)
    if m and cur:
        msg = m.group(3); msg = re.sub(r' \(`blood_donor_network`.*', '', msg)
        rows.append([cur[1], rule[cur[0]], m.group(1) + ': ' + msg[:90]]); cur = None
assert len(rows) == 8, len(rows)
T('Results of the seven rule tests (outputs/rule-tests.txt)', rows, [50, 48, 72])
H2('6.10 Files for this experiment')
add('ul', ['<b>forward-engineered-by-workbench.sql</b>, <b>sql/05_add_check_constraints_after_forward_engineer.sql</b> and two Forward Engineer screenshots (Section 6.11)', '<b>conceptual-erd-chen</b> (.drawio, .svg, .png) and <b>logical-erd-crowsfoot</b> (.drawio, .svg, .png)', '<b>sql/</b> 01_schema.sql, 02_sample_data.sql, 03_queries.sql, 04_rule_tests.sql, and <b>blood_donor_network_full.sql</b>', '<b>outputs/</b> query-results.txt, rule-tests.txt, row-counts.txt, consistency-check.txt', '<b>source/</b> every script that produced the diagrams and this report, with a README', '<b>blood_donor_network.mwb</b> (Workbench model) and two Workbench screenshots'])
H2('6.11 Forward Engineering in MySQL Workbench')
P('To prove that the model file can really create the database, the test database was dropped and Workbench\'s Database, Forward Engineer wizard was run on <b>blood_donor_network.mwb</b> against the local MySQL 8.0.46 server (9 tables and 2 triggers selected). The wizard ended with "Forward Engineer Finished Successfully" and the generated script was saved as <b>forward-engineered-by-workbench.sql</b>.')
add('img', 'Forward Engineer wizard, Review SQL Script page: the script Workbench generated from the model (file workbench-forward-engineer-script.png)', os.path.join(OUT, 'workbench-forward-engineer-script.png'), 150)
add('img', 'Forward Engineer wizard, Commit Progress page: all steps ticked and "Forward Engineer Finished Successfully" (file workbench-forward-engineer-done.png)', os.path.join(OUT, 'workbench-forward-engineer-done.png'), 150)
T('Checks run on the database that Workbench created', [['Check', 'Result'],
 ['Tables and triggers created', '9 tables, 10 foreign keys, 2 triggers'],
 ['CHECK constraints in the generated script', '<b>0 of 10</b>: Workbench 8.0 has no place for them in its model, so they are lost'],
 ['After sql/05_add_check_constraints_after_forward_engineer.sql', '10 of 10'],
 ['Comparison with a fresh build of 01_schema.sql (columns, types, nullability, keys, foreign keys and their actions, indexes, CHECK text, trigger bodies)', '109 metadata rows compared, 0 differences'],
 ['Sample data, join query and the seven rule tests run on this database', 'Row counts, query output and all seven rejections identical to the first run']], [100, 70])
P('<b>What this means:</b> if you create the database from the .mwb, run the 05 script straight afterwards, or the database will accept data that breaks the business rules (for example a donor without consent). Running <b>01_schema.sql</b> directly needs no extra step. The record is in outputs/forward-engineer-verification.txt.')
# ------------------------------------------------------------------ 7
H1('7. Consistency check against earlier experiments')
P('Every user story of the Experiment 1 backlog is supported by at least one table or column:')
T('Traceability from backlog stories to the schema', [['Story', 'Supported by'],
 ['US01 donor registers with blood group and consent', 'donor (blood_group, consent_given, consent_at), donor_phone'],
 ['US02 donor sets availability', 'donor.is_available, latitude, longitude'],
 ['US03 blood bank verifies donors', 'donor.verification_status, verified_by, verified_at'],
 ['US04 blood bank approves hospitals', 'hospital.approval_status, approved_by, approved_at'],
 ['US05 hospital raises urgent request', 'blood_request (blood_group, units_needed, urgency)'],
 ['US06 matching by blood group and distance', 'request_match.distance_km; donor.blood_group and location'],
 ['US07 donor accepts or declines', 'request_match.response, responded_at'],
 ['US08 hospital tracks responses', 'Join query Q1 (Section 6.8)'],
 ['US09 SMS delivery status', 'sms_alert (status, delivered_at, attempt_no)'],
 ['US10 hospital closes request', 'blood_request.status, closed_at'],
 ['US11 donations recorded, stock updated', 'donation, blood_stock, trigger trg_donation_stock'],
 ['US12 donor views donation history', 'donation (donor_id, donated_on, volume_ml)']], [70, 100])
T('Consistency with Experiments 1 and 2', [['Item', 'Earlier experiments', 'Experiment 3'],
 ['Scope', 'Experiment 1 excludes lab testing, patient records and payments.', 'No patient, test or payment entity exists. Consistent.'],
 ['Actors', 'Donor, Hospital, Blood bank, SMS service (external).', 'Three actors are entities. The external SMS service is represented only by the log of messages it was given (SMS_ALERT). Consistent.'],
 ['Backlog', 'Twelve stories, US01 to US12.', 'All twelve are traceable to the schema (table above).'],
 ['WBS 5.1.1 Database schema', 'Design task of 5 days (most likely) in Experiment 2.', 'This experiment is that design; it produces the schema.'],
 ['WBS 1.1.2 Consent records', 'Planned in Experiment 2.', 'donor.consent_given with a CHECK, plus consent_at.'],
 ['WBS 3.2.2 Delivery status and retry', 'Planned in Experiment 2.', 'sms_alert keeps one row per attempt, limited to three attempts. The limit of three is my assumption.'],
 ['WBS 4.2.2 Update blood stock', 'Planned in Experiment 2.', 'Trigger adds one unit to the bank\'s stock for each recorded donation.'],
 ['WBS 3.1.1 Blood group compatibility rules', 'Planned in Experiment 2.', 'Rules stay in application code and are not stored. The sample matches use the same blood group only.'],
 ['Chen ERD and database', '-', 'A script compared both. Result: CONSISTENT (outputs/consistency-check.txt). It first found three attributes missing from the diagram (hospital phone, donor city, consent time), which were added.']], [38, 58, 74])
P('Assumptions introduced here that earlier experiments did not state: a donor must wait 90 days between donations, at most three SMS attempts are made per match, and one recorded donation equals one unit of stock.')
# ------------------------------------------------------------------ 8
H1('8. Result')
P('The data requirements of the Blood Donor Network were modelled as eight entities (two of them weak, one associative) joined by eight relationships, drawn in Chen notation and as a crow\'s-foot logical ERD. The design is in 3NF with three exceptions that are explained. It was turned into nine MySQL tables with 10 foreign keys, 10 check constraints and two triggers. The script loaded cleanly on MySQL 8.0.46 with at least five rows in every table, the join query returned the expected four rows, and all seven business-rule violations were rejected by the database itself. The same schema was also saved as a MySQL Workbench model (.mwb), reopened, and forward engineered into an empty database, which then passed the same checks once the ten CHECK constraints (not storable in Workbench) were added back.')
# ------------------------------------------------------------------ 9
H1('9. Repository link and tag')
P('Repository: ______________________________')
P('Folder: <b>docs/exp3-erd/</b> · Tag: <b>exp3-final</b>')
# ------------------------------------------------------------------ 10
H1('10. AI-use declaration')
P('Claude (AI assistant) helped in procedure and report drafting.')
# ------------------------------------------------------------------ Appendix
add('page',)
H1('Appendix A: Viva answers')
VQ = [
 ('How is an M:N relationship implemented?', 'As a third table that holds one foreign key to each side. In this project the M:N between donors and requests is the table <b>request_match</b>. Its columns request_id and donor_id are both foreign keys, and the pair is declared UNIQUE. The table also holds facts that belong to the pair (distance, response, response time).'),
 ('What is a weak entity? Give an example from your project.', 'An entity that cannot be identified without its owner. <b>SMS_ALERT</b> is one: attempt number 1 means nothing until we know which match it belongs to, so its key is (match_id, attempt_no). <b>BLOOD_STOCK</b> is another, keyed by (blood_bank_id, blood_group).'),
 ('What is the difference between total and partial participation?', 'Total means every instance must take part in the relationship, partial means some may not. Every DONATION must belong to a donor (total, so donation.donor_id is NOT NULL). A donor need not have donated yet (partial).'),
 ('Give an example of a transitive dependency and remove it.', 'In the first draft of blood_request, request_id determines hospital_id and hospital_id determines hospital_name, so hospital_name depended on the key only through hospital_id. Fix: keep hospital_name in the hospital table and leave only the foreign key hospital_id in blood_request.'),
 ('Conceptual, logical and physical models: what is the difference?', 'Conceptual: entities, attributes and relationships in business words (the Chen ERD). Logical: tables, keys and normalisation but no product (the crow\'s-foot ERD). Physical: the MySQL script with exact types, ENUMs, indexes, check constraints and triggers.'),
 ('Why enforce a rule such as "no double registration" in the database as well as in code?', 'Because code can be bypassed or can have bugs, and several apps or two users clicking at the same moment can still insert the same pair. A UNIQUE key is checked by the database for every writer, atomically. In this project test T1 shows MySQL refusing a second match for the same donor and request even though the insert came from a plain SQL client with no application checks.')]
for q, a in VQ: H3 = add('h3', q); P(a)
H1('Appendix B: How to re-run everything')
add('ol', ['Run <b>blood_donor_network_full.sql</b> on a MySQL 8 server (Workbench: File, Open SQL Script, then the lightning button).', 'Run <b>sql/03_queries.sql</b> to see the query results and <b>sql/04_rule_tests.sql</b> (with "mysql --force") to see the seven rejections.', 'To rebuild the .mwb, run <b>source/make_mwb.py</b> inside MySQL Workbench (see source/README.md).', 'In <b>source/</b> run <b>python3 run_all.py</b> to rebuild the diagrams, the consistency check and the report. See source/README.md.'])
pickle.dump(B, open(os.path.join(HERE, 'blocks.pkl'), 'wb')); print(len(B), 'blocks')
