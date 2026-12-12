from pathlib import Path
import subprocess
import sys
import tempfile
import shutil
import hashlib
import os
import csv
import pandas as pd

root = Path(__file__).resolve().parent
env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MPLBACKEND="Agg")
def run(args, cwd):
    subprocess.run([sys.executable, *args], cwd=cwd, env=env, check=True)
def copy(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

# Regenerate starting inputs from the companion synthetic study.
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    run([str(root / "seed/generate_workload.py")], work)
    run([str(root / "seed/generate_tasks.py")], work)
    dest = root / "module_01/data"
    for name in ("team", "skills", "attendance"):
        copy(work / "data" / (name + ".csv"), dest / (name + ".csv"))
    cols = ["task_id","stream","week","release_day","due_day","priority","estimated_hours"]
    pd.read_csv(work / "results/synthetic_tasks.csv")[cols].to_csv(dest / "tasks.csv", index=False)

expected = {
 "attendance.csv":"a33a241a84c35f065104c47b8c5315ae6ec562a212f585edda02103b18deb445",
 "skills.csv":"90c7ac36696c7382365490ba5f1de5935cdc7fe82c39eecc9d7397d8102086b4",
 "tasks.csv":"d62d64f8bd726ad2c2292670c00739053b6339559db90d102711f1629820f450",
 "team.csv":"63c882aa812ac67ee0433f7a3656a3f96599c6f9230e87966c5131d325a6cbb7"}
for filename, sha in expected.items():
    if digest(dest / filename) != sha:
        raise RuntimeError(f"Seed input hash differs: {filename}")

with (root / "input_lineage.csv").open(newline="") as f:
    links = list(csv.DictReader(f))
for i in range(1, 11):
    folder = root / f"module_{i:02d}"
    for link in links:
        if link["input"].startswith(folder.name + "/"):
            src, dst = root / link["source"], root / link["input"]
            if digest(src) != link["sha256"]:
                raise RuntimeError(f"Upstream hash differs: {src}")
            copy(src, dst)
    notebook, = folder.glob("*.ipynb")
    run(["-m", "jupyter", "nbconvert", "--execute", "--to", "notebook", "--inplace",
         "--ExecutePreprocessor.timeout=600", notebook.name], folder)
print("All ten notebooks executed with verified upstream inputs.")
