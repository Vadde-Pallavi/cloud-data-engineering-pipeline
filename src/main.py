
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

scripts = [
    "transform.py",
    "validate.py",
    "clean_data.py",
    "pipeline.py",
    "storage.py"
]

for script in scripts:
    script_path = BASE_DIR / "src" / script

    print(f"\nRunning {script}...")

    result = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=BASE_DIR
    )

    if result.returncode != 0:
        print(f"Pipeline stopped! Error in {script}")
        sys.exit(result.returncode)

print("\nComplete data engineering pipeline executed successfully!")
