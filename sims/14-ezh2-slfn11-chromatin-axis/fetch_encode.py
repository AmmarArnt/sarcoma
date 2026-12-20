#!/usr/bin/env python
"""Sim 14 — fetch ENCODE histone-ChIP peak calls for round-cell sarcoma lines.

Real data only. Writes nothing on failure; a failed download is reported as a failure.
Caches under this sim's own data/ (gitignored) and prints sha256 for the MANIFEST.

Usage:  .venv/bin/python sims/14-ezh2-slfn11-chromatin-axis/fetch_encode.py
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import sys

import requests

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data"
DATA.mkdir(exist_ok=True)

ENCODE = "https://www.encodeproject.org"
HDR = {"accept": "application/json", "User-Agent": "research-client/1.0"}

# Biosamples to try. A673 is the ENCODE Ewing sarcoma line (EWSR1-FLI1).
# SK-N-MC is a second Ewing line; included so the result is not single-line.
BIOSAMPLES = ["A673", "SK-N-MC"]
MARKS = ["H3K27me3", "H3K4me3", "H3K27ac"]


def sha256(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def experiments(biosample: str, mark: str) -> list[dict]:
    url = (
        f"{ENCODE}/search/?type=Experiment&assay_title=Histone+ChIP-seq"
        f"&biosample_ontology.term_name={biosample}&target.label={mark}"
        "&status=released&format=json&limit=25"
    )
    r = requests.get(url, headers=HDR, timeout=90)
    if r.status_code == 404:
        return []
    r.raise_for_status()
    return r.json().get("@graph", [])


def pick_peak_file(acc: str) -> dict | None:
    """Prefer replicated/pseudoreplicated peaks on GRCh38, bed over bigBed."""
    r = requests.get(f"{ENCODE}/experiments/{acc}/?format=json", headers=HDR, timeout=90)
    r.raise_for_status()
    files = r.json().get("files", [])
    cands = [
        f
        for f in files
        if f.get("file_format") == "bed"
        and f.get("assembly") == "GRCh38"
        and f.get("status") == "released"
        and "peaks" in (f.get("output_type") or "")
    ]
    if not cands:
        return None
    rank = {
        "replicated peaks": 0,
        "pseudoreplicated peaks": 1,
        "peaks": 2,
        "stable peaks": 1,
    }
    cands.sort(key=lambda f: (rank.get(f.get("output_type"), 9), -(f.get("file_size") or 0)))
    return cands[0]


def main() -> int:
    manifest: list[dict] = []
    failures: list[str] = []
    for bs in BIOSAMPLES:
        for mark in MARKS:
            try:
                exps = experiments(bs, mark)
            except Exception as exc:  # network / API failure is reported, never papered over
                failures.append(f"{bs}/{mark}: experiment search failed: {exc}")
                continue
            if not exps:
                failures.append(f"{bs}/{mark}: no released ENCODE experiment")
                continue
            acc = exps[0]["accession"]
            try:
                f = pick_peak_file(acc)
            except Exception as exc:
                failures.append(f"{bs}/{mark}/{acc}: file listing failed: {exc}")
                continue
            if f is None:
                failures.append(f"{bs}/{mark}/{acc}: no GRCh38 bed peak file")
                continue
            out = DATA / f"{bs.replace('/', '_')}_{mark}_{f['accession']}.bed.gz"
            if not out.exists():
                url = ENCODE + f["href"]
                try:
                    with requests.get(url, headers={"User-Agent": "research-client/1.0"},
                                      timeout=300, stream=True) as resp:
                        resp.raise_for_status()
                        tmp = out.with_suffix(out.suffix + ".part")
                        with tmp.open("wb") as fh:
                            for chunk in resp.iter_content(1 << 20):
                                fh.write(chunk)
                        tmp.rename(out)
                except Exception as exc:
                    failures.append(f"{bs}/{mark}/{f['accession']}: download failed: {exc}")
                    continue
            manifest.append(
                {
                    "biosample": bs,
                    "mark": mark,
                    "experiment": acc,
                    "file": f["accession"],
                    "output_type": f.get("output_type"),
                    "file_format_type": f.get("file_format_type"),
                    "assembly": f.get("assembly"),
                    "path": out.name,
                    "bytes": out.stat().st_size,
                    "sha256": sha256(out),
                    "url": ENCODE + f["href"],
                }
            )
            print(f"OK  {bs} {mark} {acc} {f['accession']} {f.get('output_type')} "
                  f"{out.stat().st_size} bytes")

    (DATA / "encode_manifest.json").write_text(json.dumps(manifest, indent=2))
    if failures:
        print("\nFAILURES (recorded, not worked around):", file=sys.stderr)
        for line in failures:
            print("  " + line, file=sys.stderr)
    (DATA / "encode_failures.json").write_text(json.dumps(failures, indent=2))
    return 0 if manifest else 1


if __name__ == "__main__":
    raise SystemExit(main())
