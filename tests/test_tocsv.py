import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "toCSV.py"
SAMPLE = Path("/tmp/scratchpad/sample_trace.json")


def test_tocsv_outputs_expected_row():
    result = subprocess.run(
        [sys.executable, str(SCRIPT), str(SAMPLE)],
        capture_output=True, text=True, check=True,
    )
    assert result.stdout.strip() == "1000,1.0,2.0,3000,250,90"


def test_tocsv_usage_error_without_argument():
    result = subprocess.run(
        [sys.executable, str(SCRIPT)],
        capture_output=True, text=True,
    )
    assert result.returncode == 1
    assert "usage:" in result.stderr
