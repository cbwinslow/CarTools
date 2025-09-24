#!/usr/bin/env python3
# File: validate_tree.py
# Date: 2025-09-23
# Author: Blaine & GPT-5 Thinking (co-authored)
# Summary: Validate AutoInspect folder layout; flag duplicates; optional hashes & JSON.

import argparse, hashlib, json, os, sys, re
from pathlib import Path

MANIFEST = [
    # Required runtime
    {"path": ".env.example",                                      "required": True},
    {"path": "project/api/Dockerfile",                            "required": True},
    {"path": "project/api/requirements.txt",                      "required": True},
    {"path": "project/api/app/main.py",                           "required": True},
    {"path": "project/api/app/routers/uploads.py",                "required": True},
    {"path": "project/api/app/routers/reports.py",                "required": True},
    {"path": "project/api/app/routers/inference.py",              "required": True},
    {"path": "project/api/app/routers/valuation.py",              "required": True},
    {"path": "project/api/app/services/storage.py",               "required": True},
    {"path": "project/api/app/services/report.py",                "required": True},
    {"path": "project/api/app/services/inference.py",             "required": True},
    {"path": "project/api/app/services/valuation.py",             "required": True},
    {"path": "project/web/Dockerfile",                            "required": True},
    {"path": "project/web/package.json",                          "required": True},
    {"path": "project/web/pages/index.js",                        "required": True},
    {"path": "project/infra/compose/docker-compose.yml",          "required": True},

    # Optional-but-expected extras from earlier scaffolds
    {"path": "project/api/app/routers/health.py",                 "required": False},
    {"path": "project/api/app/routers/vin.py",                    "required": False},
    {"path": "project/api/app/routers/inspections.py",            "required": False},
    {"path": "project/api/app/routers/feedback.py",               "required": False},
    {"path": "project/api/app/workers/celery_app.py",             "required": False},
    {"path": "project/scripts/bootstrap.sh",                      "required": False},

    # Docs
    {"path": "docs/product/Photo_Capture_Guide.pdf",              "required": False},
    {"path": "docs/architecture/TECH_STACK.md",                   "required": False},
    {"path": "docs/data/DATA_SCHEMA.md",                          "required": False},
    {"path": "docs/data/ONTOLOGY.md",                             "required": False},
    {"path": "docs/devops/DEPLOYMENT.md",                         "required": False},
    {"path": "docs/legal/LEGAL_COMPLIANCE.md",                    "required": False},
    {"path": "docs/product/FEATURE_MATRIX.md",                    "required": False},
    {"path": "docs/product/GAMEPLAN.md",                          "required": False},
    {"path": "docs/product/TASKS.md",                             "required": False},
    {"path": "docs/requirements/SRS.md",                          "required": False},
    {"path": "docs/security/SECURITY.md",                         "required": False},
    {"path": "docs/FOLDERS.md",                                   "required": False},
]

DUPLICATE_SUFFIX_RE = re.compile(r"^(?P<base>.+)\s+\(\d+\)(?P<ext>\.[^.]+)?$")

def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1<<16), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".", help="Repo root (default: .)")
    ap.add_argument("--hash", action="store_true", help="Compute SHA256 for found files")
    ap.add_argument("--json", default=None, help="Write JSON report to path")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    if not root.exists():
        print(f"ERROR: root not found: {root}", file=sys.stderr)
        sys.exit(2)

    expected = {(root / i["path"]).resolve(): i for i in MANIFEST}
    results = []
    missing_required = 0

    for ep, meta in expected.items():
        exists = ep.exists()
        r = {"path": str(ep.relative_to(root)), "required": meta["required"], "exists": exists}
        if exists and args.hash and ep.is_file():
            r["sha256"] = sha256_file(ep)
        results.append(r)
        if meta["required"] and not exists:
            missing_required += 1

    # Duplicate detection: files ending with " (1).ext", " (2).ext", etc.
    duplicates = []
    for fp in root.rglob("*"):
        if not fp.is_file(): continue
        m = DUPLICATE_SUFFIX_RE.match(fp.name)
        if not m: continue
        base = m.group("base")
        ext = m.group("ext") or ""
        canonical = fp.with_name(base + ext)
        duplicates.append({
            "duplicate": str(fp.relative_to(root)),
            "canonical": str(canonical.relative_to(root)),
            "canonical_exists": canonical.exists(),
        })

    # Find extras within known subtrees
    known_dirs = [
        "project", "docs", "."
    ]
    expected_paths = set(expected.keys())
    extras = []
    SKIP_SUFFIXES = (".pyc", ".pyo", ".DS_Store")
    SKIP_PARTS = ("node_modules", ".next", "__pycache__", "mlruns", "mlflow.db")
    for kd in known_dirs:
        kroot = (root / kd).resolve()
        if not kroot.exists(): continue
        for fp in kroot.rglob("*"):
            if not fp.is_file(): continue
            if any(part in fp.parts for part in SKIP_PARTS): continue
            if fp.suffix in SKIP_SUFFIXES: continue
            if fp not in expected_paths:
                extras.append(str(fp.relative_to(root)))

    # Print
    print("\nAutoInspect Folder Validation")
    print(f"Root: {root}")
    print("-"*72)
    print(f"{'REQ':<4} {'STATUS':<7} PATH")
    print("-"*72)
    for r in results:
        print(f"{'Y' if r['required'] else 'N':<4} "
              f"{'FOUND' if r['exists'] else 'MISS':<7} {r['path']}")

    if duplicates:
        print("\nDuplicates with '(n)' suffix found:")
        for d in duplicates:
            print(f"  dup: {d['duplicate']}  -> canonical: {d['canonical']}  (exists={d['canonical_exists']})")

    if extras:
        print("\nExtras (FYI):")
        for e in extras:
            print(f"  + {e}")

    if args.json:
        out = {
            "root": str(root),
            "results": results,
            "duplicates": duplicates,
            "extras": extras,
            "missing_required": missing_required,
        }
        Path(args.json).write_text(json.dumps(out, indent=2))
        print(f"\nJSON report: {args.json}")

    if missing_required:
        print(f"\nERROR: {missing_required} required file(s) missing.", file=sys.stderr)
        sys.exit(1)

    print("\nOK: All required files are present.")
    sys.exit(0)

if __name__ == "__main__":
    main()
