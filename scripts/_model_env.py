"""Shared environment plumbing for the repo's Hugging Face model CLIs.

Used by `scripts/research_models.py` (research-assist layer, docs/12).

`scripts/openmed_ner.py` (NER grounding, docs/07) deliberately keeps its own copy of this
logic rather than importing it: grounding is on the critical path for every agent and that
script already works, so a refactor there buys tidiness at the cost of regression risk.
Consolidate if a third model CLI appears (ADR-0024, "Honest trade-offs").

Everything here must be importable WITHOUT importing torch, transformers or openmed:
the offline decision and the venv re-exec both have to happen before those land.
"""
from __future__ import annotations

import importlib.util
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

#: Exit code meaning "the model weights are not here and the Hub cannot be reached".
#: Callers must then record the step as NOT RUN - never invent scores (CLAUDE.md section 5).
EXIT_UNAVAILABLE = 3

INSTALL_HINT = (
    "Create the venv in the main checkout:\n"
    "  python3.13 -m venv .venv\n"
    "  Apple Silicon: .venv/bin/pip install --upgrade pip 'openmed[mlx]' torch\n"
    "  Linux / other: .venv/bin/pip install --upgrade pip 'openmed[hf]' torch\n"
    "or point SARCOMA_VENV at an existing venv that has the dependency installed."
)

UNAVAILABLE_HINT = (
    "Fix one of:\n"
    "  - allow huggingface.co, *.hf.co and cas-bridge.xethub.hf.co in this environment's network\n"
    "    policy (cloud sessions: https://code.claude.com/docs/en/claude-code-on-the-web), then retry;\n"
    "  - run the script's `--prefetch` on a machine with Hub access and copy its\n"
    "    ~/.cache/huggingface/hub (and ~/.cache/openmed on Apple Silicon) here.\n"
    "Until then record the step as NOT RUN (CLAUDE.md section 5). Do not invent scores."
)


# --------------------------------------------------------------------------- venv


def candidate_venvs() -> list[Path]:
    """Where the project venv might live, most-specific first.

    A git worktree has no `.venv` of its own, so the main checkout's venv (next to the
    shared `.git` dir) is included. `SARCOMA_VENV` overrides everything.
    """
    cands: list[Path] = []
    if os.environ.get("SARCOMA_VENV"):
        cands.append(Path(os.environ["SARCOMA_VENV"]).expanduser())
    cands.append(ROOT / ".venv")
    try:
        common = subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "--path-format=absolute", "--git-common-dir"],
            capture_output=True, text=True, timeout=10,
        ).stdout.strip()
        if common:
            cands.append(Path(common).parent / ".venv")
    except (OSError, subprocess.SubprocessError):
        pass
    seen, out = set(), []
    for c in cands:
        key = str(c.resolve()) if c.exists() else str(c)
        if key not in seen:
            seen.add(key)
            out.append(c)
    return out


def ensure_interpreter(module: str, script: Path, env_flag: str) -> None:
    """Re-exec into a venv that can import `module`, without importing it here.

    `env_flag` guards against an exec loop if the venv also lacks the module.
    """
    if importlib.util.find_spec(module) is not None:
        return
    if not os.environ.get(env_flag):
        for venv in candidate_venvs():
            py = venv / "bin" / "python"
            if py.exists() and Path(sys.prefix).resolve() != venv.resolve():
                os.environ[env_flag] = "1"
                os.execv(str(py), [str(py), str(script.resolve()), *sys.argv[1:]])
    tried = ", ".join(str(v) for v in candidate_venvs())
    sys.stderr.write(
        f"error: {module} is not importable (looked in: {tried}).\n{INSTALL_HINT}\n"
    )
    sys.exit(2)


# --------------------------------------------------------------------------- HF cache


def hf_cache_dir() -> Path:
    if os.environ.get("HF_HUB_CACHE"):
        return Path(os.environ["HF_HUB_CACHE"]).expanduser()
    if os.environ.get("HF_HOME"):
        return Path(os.environ["HF_HOME"]).expanduser() / "hub"
    return Path.home() / ".cache" / "huggingface" / "hub"


def is_cached(repo: str) -> bool:
    """True when a complete-enough snapshot of `repo` is in the local HF cache."""
    if not repo:
        return False
    snaps = hf_cache_dir() / ("models--" + repo.replace("/", "--")) / "snapshots"
    return any(snaps.glob("*/config.json"))


def hub_reachable(repo: str) -> str:
    """One-line diagnosis of Hub reachability. Never raises."""
    import urllib.error
    import urllib.request

    endpoint = os.environ.get("HF_ENDPOINT", "https://huggingface.co").rstrip("/")
    url = f"{endpoint}/api/models/{repo}"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=10) as r:
            return f"ok (HTTP {r.status})"
    except urllib.error.HTTPError as e:
        return f"BLOCKED (HTTP {e.code})"
    except Exception as e:  # noqa: BLE001 - any network failure is a diagnosis, not a crash
        return f"UNREACHABLE ({type(e).__name__}: {str(e)[:80]})"


def go_offline_if_complete(repos: list[str]) -> bool:
    """Set HF_HUB_OFFLINE=1 when every needed repo is already cached.

    A blocked or rate-limited Hub then cannot break a run that needs no download.
    Returns True when offline mode was engaged.
    """
    if "HF_HUB_OFFLINE" in os.environ:
        return os.environ["HF_HUB_OFFLINE"] == "1"
    if repos and all(is_cached(r) for r in repos):
        os.environ["HF_HUB_OFFLINE"] = "1"
        return True
    return False
