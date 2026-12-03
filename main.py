import json
import os
import pathlib

CAP = 600
BASE = pathlib.Path(__file__).resolve().parent

def gate(text):
    return 1 <= len(text) <= CAP

def save(text):
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes((text + "\n").encode("utf-8"))

recipe = (BASE / "entry.txt").read_text(encoding="utf-8").strip()
if gate(recipe):
    save(recipe)
    print(json.dumps({"valid": True, "chars": len(recipe), "cap": CAP}))
else:
    raise SystemExit(f"gate fail: {len(recipe)}")
