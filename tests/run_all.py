#!/usr/bin/env python3
"""
Minimal deterministic test runner.

- Discovers tests in tests/T-*/test.json
- If tests/T-XXXX/run.sh exists, executes it (bash) to produce tests/T-XXXX/out/
- Validates presence of expected artifacts
- Verifies sha256 in expected.sha256 if present

This is intentionally lightweight: no pytest dependency.
"""

import json, os, sys, glob, hashlib, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TESTS_DIR = ROOT / "tests"

def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def run_one(test_dir: Path) -> bool:
    test_json = test_dir / "test.json"
    with test_json.open("r", encoding="utf-8") as f:
        meta = json.load(f)

    tid = meta.get("id", test_dir.name)
    title = meta.get("title", "")
    print(f"\n== {tid} :: {title}")

    # ensure out dir exists
    out_dir = test_dir / "out"
    out_dir.mkdir(exist_ok=True)

    run_sh = test_dir / "run.sh"
    if run_sh.exists():
        run_sh.chmod(0o755)
        print(f"-> running {run_sh.relative_to(ROOT)}")
        proc = subprocess.run(["bash", str(run_sh)], cwd=str(test_dir), capture_output=True, text=True)
        if proc.stdout:
            print(proc.stdout.strip())
        if proc.returncode != 0:
            if proc.stderr:
                print(proc.stderr.strip(), file=sys.stderr)
            print(f"!! runner failed with code {proc.returncode}", file=sys.stderr)
            return False
    else:
        print("-> no run.sh (structure-only validation)")

    ok = True

    # validate listed artifacts exist (if they are declared)
    artifacts = meta.get("artifacts", [])
    for a in artifacts:
        p = test_dir / a
        if not p.exists():
            print(f"!! missing artifact: {p.relative_to(ROOT)}", file=sys.stderr)
            ok = False

    # verify expected.sha256 if present
    sha_file = test_dir / "expected.sha256"
    if sha_file.exists():
        expected = sha_file.read_text(encoding="utf-8").strip().split()[0]
        # default target file: expected.json unless test.json specifies otherwise
        target = test_dir / "expected.json"
        if target.exists():
            actual = sha256_file(target)
            if actual != expected:
                print(f"!! sha256 mismatch for {target.name}\n   expected: {expected}\n   actual:   {actual}", file=sys.stderr)
                ok = False
            else:
                print(f"-> sha256 ok: {actual[:12]}…")
        else:
            print(f"!! expected.sha256 exists but expected.json missing", file=sys.stderr)
            ok = False

    if ok:
        print("✅ PASS")
    else:
        print("❌ FAIL")
    return ok

def main():
    test_jsons = sorted(TESTS_DIR.glob("T-*/test.json"))
    if not test_jsons:
        print("No tests found under tests/T-*/test.json")
        return 0

    failed = 0
    for tj in test_jsons:
        if not run_one(tj.parent):
            failed += 1

    print(f"\nDone. Passed: {len(test_jsons) - failed}  Failed: {failed}")
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
