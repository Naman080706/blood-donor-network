import subprocess, sys, os
h = os.path.dirname(os.path.abspath(__file__))
for s in ("build_chen.py", "build_crow.py", "check_consistency.py", "build_report.py", "render_report.py"):
    subprocess.run([sys.executable, os.path.join(h, s)], check=True, cwd=h)
