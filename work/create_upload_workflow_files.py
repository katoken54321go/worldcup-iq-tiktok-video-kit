import argparse
import json
from pathlib import Path

from upload_workflow import write_upload_workflow_files


ROOT = Path(__file__).resolve().parents[1]
OUTPUTS_DIR = ROOT / "outputs"


def load_timing(output_dir):
    timing_path = output_dir / "sync_timing.json"
    if not timing_path.exists():
        return {}
    return json.loads(timing_path.read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(
        description="Create TikTok upload_plan.txt and scheduled_status.json files."
    )
    parser.add_argument(
        "output_dirs",
        nargs="*",
        help="Specific output directory names or paths. Defaults to every outputs/worldcup_iq_* directory.",
    )
    parser.add_argument("--schedule-time", default="19:30", help="Default TikTok schedule time.")
    args = parser.parse_args()

    if args.output_dirs:
        output_dirs = []
        for item in args.output_dirs:
            path = Path(item)
            if path.is_absolute():
                output_dirs.append(path)
                continue
            root_path = ROOT / path
            outputs_path = OUTPUTS_DIR / path
            output_dirs.append(root_path if root_path.exists() else outputs_path)
    else:
        output_dirs = sorted(path for path in OUTPUTS_DIR.glob("worldcup_iq_*") if path.is_dir())

    written = []
    for output_dir in output_dirs:
        timing = load_timing(output_dir)
        status = write_upload_workflow_files(
            output_dir,
            timing=timing,
            default_schedule_time=args.schedule_time,
        )
        written.append({"output_dir": output_dir.name, "posts": len(status["posts"])})

    for item in written:
        print(f"{item['output_dir']}: {item['posts']} posts")


if __name__ == "__main__":
    main()
