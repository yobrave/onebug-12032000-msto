import json
import os
import pathlib

LIMIT = 600
HERE = pathlib.Path(__file__).resolve().parent

def build():
    text = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    if not (1 <= len(text) <= LIMIT):
        raise SystemExit(f"gate: {len(text)} chars")
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes((text + "\n").encode("utf-8"))
    return len(text)

print(json.dumps({"valid": True, "chars": build()}))
