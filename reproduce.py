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

# Revision inputs differ intentionally; record their hashes rather than compare to v1.
manifest = [{"path": str(p.relative_to(root)), "sha256": digest(p)} for p in sorted(dest.glob("*.csv"))]

with (root / "input_lineage.csv").open(newline="") as f:
    links = list(csv.DictReader(f))
for i in range(1, 11):
    folder = root / f"module_{i:02d}"
    for link in links:
        if link["input"].startswith(folder.name + "/"):
            src, dst = root / link["source"], root / link["input"]
            copy(src, dst)
            assert digest(src) == digest(dst)
            manifest.append({"path": str(dst.relative_to(root)), "sha256": digest(dst)})
    notebook, = folder.glob("*.ipynb")
    run(["-m", "jupyter", "nbconvert", "--execute", "--to", "notebook", "--inplace",
         "--ExecutePreprocessor.timeout=600", notebook.name], folder)
(root / "reproduction").mkdir(exist_ok=True)
pd.DataFrame(manifest).to_csv(root / "reproduction/revision_input_hashes.csv", index=False)
print("All ten notebooks executed; revision input hashes recorded.")
