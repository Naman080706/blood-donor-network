# Experiment 3 source files - Naman Jain, 24BKT0140

Run `python3 run_all.py` (needs Python 3, `pip install -r requirements.txt`, and `rsvg-convert` from librsvg).

| File | Purpose |
|---|---|
| erd_scene.py | Small library: one scene -> draw.io XML and SVG |
| build_chen.py | Conceptual ERD (Chen) -> ../conceptual-erd-chen.* |
| model.json | Tables, columns, keys and foreign keys read from the MySQL 8.0.46 database (information_schema) |
| build_crow.py | Logical crow's-foot ERD from model.json -> ../logical-erd-crowsfoot.* |
| check_consistency.py | Compares the Chen diagram with the database -> ../outputs/consistency-check.txt |
| build_report.py, render_report.py | Report content, then PDF / Word / Markdown |

`model.json` and `outputs/*.txt` are recorded results from the real MySQL run. To regenerate them, load
`../blood_donor_network_full.sql` into MySQL 8 and run the queries in `../sql/`.

## The Workbench model (.mwb)
`make_mwb.py` runs *inside* MySQL Workbench 8.0 (Linux, headless on a virtual display):
`LANG=en_US.UTF-8 mysql-workbench --force-sw-render --run-script=make_mwb.py --quit-when-done`.
It imports the SQL, builds one diagram and calls saveModel(); Workbench then opens a Save dialog that has to be answered
with the file name (done with xdotool when it was made). `verify_mwb.py` reopens the saved file and writes `verify_mwb.log`.
On your own laptop it is simpler to do it by hand: File > Import > Reverse Engineer MySQL Create Script, choose
`blood_donor_network_full.sql`, tick "Place imported objects on a diagram", then File > Save Model As.

## Forward Engineer test
Done in the Workbench GUI on a virtual display (Database > Forward Engineer). Workbench's model cannot hold CHECK constraints,
so run `../sql/05_add_check_constraints_after_forward_engineer.sql` after forward engineering. Evidence: `../outputs/forward-engineer-verification.txt`.
`check_drawio.py` structurally checks the two .drawio files.
