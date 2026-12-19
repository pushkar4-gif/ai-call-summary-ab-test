"""Run the whole project with one command:  python run_all.py
Works from any folder. Steps: power analysis -> simulate data -> analyse experiment."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for script in ("power_analysis.py", "simulate_data.py", "analyze_experiment.py"):
    print(f"\n=== Running src/{script} ===")
    subprocess.run([sys.executable, str(ROOT / "src" / script)], check=True, cwd=ROOT)
print("\nDone. See results/results.json and results/experiment_summary.png")
