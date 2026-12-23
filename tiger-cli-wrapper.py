import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"

if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import config  # noqa: E402

STEPS = {
    1: ("01_download_and_clean.py", "Extract raw archive and export cleaned metadata/counts"),
    2: ("02_qc_and_normalize.py", "Filter empty samples and compute log2(count + 1)"),
    3: ("03_differential_expression.py", "Compute probe summary stats and top probes"),
    4: ("04_visualize.py", "Generate summary figures"),
    5: ("05_annotate_probes.py", "Map RTS_ID probes to gene annotations"),
    6: ("06_attach_geo_metadata.py", "Fetch GEO titles and parse subjects/segments/controls"),
    7: ("07_compare_ileum_seg.py", "Compare 435-2 vs 436-21 within a chosen ileum segment"),
}


def run_step(step_num: int, segment: str | None = None) -> None:
    script_name, desc = STEPS[step_num]
    script_path = SRC / script_name
    env = os.environ.copy()
    if segment:
        env["TIGER_SEGMENT"] = segment

    print(f"\n=== [Step {step_num:02d}] {script_name}: {desc} ===")
    result = subprocess.run([sys.executable, str(script_path)], cwd=ROOT, env=env)
    if result.returncode != 0:
        sys.exit(result.returncode)


def show_status() -> None:
    print(f"Project root:   {config.BASE_DIR}")
    print(f"GEO accession:  {config.GEO_ACCESSION}")
    print(f"FDR alpha:      {config.FDR_ALPHA}")
    print("\nTracked directories:")
    for label, path in [
        ("Raw data", config.DATA_RAW_DIR),
        ("Processed data", config.DATA_PROCESSED_DIR),
        ("Results", config.RESULTS_DIR),
    ]:
        exists = "exists" if path.exists() else "missing"
        print(f"  {label:<16} {path} ({exists})")


def main() -> None:
    parser = argparse.ArgumentParser(prog="tiger", description="CLI wrapper for Project TIGER")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("list", help="List all pipeline steps")
    subparsers.add_parser("status", help="Show config values and output directories")

    step_cmd = subparsers.add_parser("step", help="Run a single pipeline step (1-7)")
    step_cmd.add_argument("number", type=int, choices=STEPS.keys())
    step_cmd.add_argument("--segment", type=str, help="Optional segment name (e.g., CD45, panCK)")

    run_cmd = subparsers.add_parser("run", help="Run a range of pipeline steps")
    run_cmd.add_argument("--from", dest="start", type=int, default=1, choices=STEPS.keys())
    run_cmd.add_argument("--to", dest="end", type=int, default=7, choices=STEPS.keys())
    run_cmd.add_argument("--segment", type=str, help="Optional segment name (e.g., CD45, panCK)")

    args = parser.parse_args()

    if args.command == "list":
        for num, (script, desc) in STEPS.items():
            print(f"  {num:02d}  {script:<32} {desc}")
    elif args.command == "status":
        show_status()
    elif args.command == "step":
        run_step(args.number, segment=args.segment)
    elif args.command == "run":
        if args.start > args.end:
            parser.error("--from cannot be greater than --to")
        for num in range(args.start, args.end + 1):
            run_step(num, segment=args.segment)


if __name__ == "__main__":
    main()
