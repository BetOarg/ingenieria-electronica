"""Run the RLC netlist and verify its transient response measurements."""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path


HERE = Path(__file__).resolve().parent
NETLIST = HERE / "rlc-transitorio.cir"
LOG = HERE / "ngspice-run.log"


def read_measurement(log_text: str, name: str) -> float:
    pattern = rf"(?im)^\s*{re.escape(name)}\s*=\s*([-+0-9.eE]+)"
    match = re.search(pattern, log_text)
    if match is None:
        raise RuntimeError(f"Measurement '{name}' was not found in ngspice log.")
    return float(match.group(1))


def main() -> None:
    executable = shutil.which("ngspice")
    if executable is None:
        raise SystemExit("ngspice was not found. Install it from the official package source.")

    completed = subprocess.run(
        [executable, "-b", "-o", str(LOG), str(NETLIST)],
        cwd=HERE,
        check=False,
        text=True,
        capture_output=True,
    )
    if completed.returncode != 0:
        raise SystemExit(
            f"ngspice failed with exit code {completed.returncode}. "
            f"stdout={completed.stdout}\nstderr={completed.stderr}"
        )

    log_text = LOG.read_text(encoding="utf-8", errors="replace")
    final_voltage = read_measurement(log_text, "vfinal")
    peak_voltage = read_measurement(log_text, "vmax")

    print(f"Capacitor voltage at 19 ms: {final_voltage:.6f} V")
    print(f"Peak capacitor voltage: {peak_voltage:.6f} V")

    if not 0.98 <= final_voltage <= 1.02:
        raise SystemExit("FAIL: final capacitor voltage is outside 1.00 V +/- 0.02 V.")
    if not 1.05 <= peak_voltage <= 1.30:
        raise SystemExit("FAIL: transient peak is outside the expected underdamped range.")

    print("PASS: RLC transient response is within reference bounds.")


if __name__ == "__main__":
    main()
