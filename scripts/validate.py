"""Check the published data: files, SHA-256 hashes and the recorded CAD checks.

Run from the repository root:  uv run scripts/validate.py
"""
import hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIN_IOU = 0.85
errors = []


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


manifest = json.loads((ROOT / "cars" / "manifest.json").read_text(encoding="utf-8"))
for car in manifest:
    name = car["name"]
    for key in ("img",):
        if not (ROOT / car[key]).is_file():
            errors.append(f"{name}: missing {car[key]}")
    for rel, info in car["files"].items():
        path = ROOT / info["path"]
        if not path.is_file():
            errors.append(f"{name}: missing {info['path']}")
        elif sha(path) != info["sha256"]:
            errors.append(f"{name}: SHA-256 mismatch for {info['path']}")
    checks = json.loads((ROOT / car["path"] / "checks.json").read_text(encoding="utf-8"))
    if checks["invalid"]:
        errors.append(f"{name}: invalid solids {checks['invalid']}")
    if checks["CLI_closed"] != checks["STEP_solids"] or checks["STEP_solids"] != car["valid_solids"]:
        errors.append(f"{name}: solid counts disagree")
    if not checks["STL_watertight"]:
        errors.append(f"{name}: STL is not watertight")
    low = {k: v for k, v in checks["IoU"].items() if v < MIN_IOU}
    if low:
        errors.append(f"{name}: IoU below {MIN_IOU}: {low}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(manifest)} cars, {sum(c['valid_solids'] for c in manifest)} solids, all hashes match")
