"""Rebuilds every Experiment 2 output in docs/exp2-wbs/ from the task data in data.py.
Run from anywhere:  python run_all.py
"""
import subprocess, sys, os
here=os.path.dirname(os.path.abspath(__file__))
for script in ['figs.py','build_report.py','render_report.py']:
    print('==',script); subprocess.run([sys.executable,os.path.join(here,script)],check=True,cwd=here)
print('Done. Outputs are in',os.path.abspath(os.path.join(here,'..')))
