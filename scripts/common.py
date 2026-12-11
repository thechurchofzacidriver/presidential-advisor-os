"""Shared helpers for presidential-advisor-os scripts (stdlib + PyYAML only, no network).

Exit codes: EXIT_OK=0 success, EXIT_FAIL=1 validation/test failure, EXIT_USAGE=2 usage or IO error,
EXIT_DEP=3 optional dependency missing.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import unicodedata

EXIT_OK, EXIT_FAIL, EXIT_USAGE, EXIT_DEP = 0, 1, 2, 3
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "manifest.yaml")

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.stderr.write("error: وابستگی نصب نیست: PyYAML (pip install pyyaml)\n")
    sys.exit(EXIT_DEP)

# v5.3 defaults; manifest `settings` overrides. These are heuristic calibration defaults, not estimates.
DEFAULT_SETTINGS = {
    "router_confidence_threshold": 0.60,
    "max_linkage_depth": 2,
    "max_contract_retries": 2,
    "min_epistemic_priors": 2,
    "falsifier_missing_confidence_cap": 0.30,
    "max_genealogy_terms": 8,
    "counter_vector_method": "rank_reversal",
    "uniform_spread_threshold": 0.05,
    "mode": "full",
    "max_primary_modules": 6,
    "max_total_invocations": 24,
    "quick_max_total_invocations": 12,
    "min_route_score": 4,
    "genealogy_batch": True,
    "confidence_constants": {
        "simulated_cap": 0.70, "degraded_cap": 0.50,
        "contra_unresolved": 0.90, "contra_resolved": 0.97,
        "gap_per_item": 0.03, "gap_cap": 0.30,
        "fail_factor": 0.85, "link_factor": 0.97, "frag_factor": 0.92,
        "band_high": 0.75, "band_medium": 0.50,
    },
    "utility_constants": {"robust_threshold": 0.50, "moderate_threshold": 0.20, "perturbation_delta": 0.10},
}
CRITERIA = ["sovereignty", "worker_welfare", "geopolitical_alignment", "distributive_justice", "growth", "stability"]
OPTIONAL_CRITERIA = ["environmental_sustainability"]


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_manifest(path=MANIFEST):
    return load_yaml(path)


def settings(manifest=None):
    """Merged settings: defaults <- manifest.settings (nested dicts merged one level)."""
    s = json.loads(json.dumps(DEFAULT_SETTINGS))
    for k, v in ((manifest or {}).get("settings") or {}).items():
        if isinstance(v, dict) and isinstance(s.get(k), dict):
            s[k].update(v)
        else:
            s[k] = v
    return s


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(path) -> str:
    with open(path, "rb") as f:
        return sha256_bytes(f.read())


# ---------- text normalisation ----------
_FA_MAP = str.maketrans({"ي": "ی", "ك": "ک", "ى": "ی", "ة": "ه", "‌": " ", "‏": "", "‎": "",
                         "ـ": "", "أ": "ا", "إ": "ا", "ۀ": "ه", "ٔ": ""})
_FA_LETTER = "؀-ۿ"


def normalize(text: str) -> str:
    """NFKC + casefold + Persian letter unification + ZWNJ->space + whitespace collapse."""
    t = unicodedata.normalize("NFKC", text or "").casefold().translate(_FA_MAP)
    return re.sub(r"\s+", " ", t).strip()


_FA_SUFFIX = r"(?:هایی|های|ها|ای|اش|مان|تان|شان)?"  # no bare ی: «آبی» (blue) must not match «آب»


def phrase_regex(phrase: str):
    """Word-boundary regex for a trigger phrase; Persian words may carry common suffixes.

    'آب' matches 'آب', 'آبِ' and 'آب‌ها' but not 'آبان' or 'آبی'.
    """
    p = normalize(phrase)
    body = re.escape(p).replace(r"\-", "\x00").replace(r"\ ", "\x00").replace("\x00", r"[\s\-]+")  # 'local content' == 'local-content'
    if re.search(f"[{_FA_LETTER}]", p):
        return re.compile(rf"(?<![{_FA_LETTER}\w]){body}{_FA_SUFFIX}(?![{_FA_LETTER}\w])")
    return re.compile(rf"(?<![\w]){body}(?:s|es)?(?![\w])")


def has_phrase(text_norm: str, phrase: str) -> bool:
    return phrase_regex(phrase).search(text_norm) is not None


def dedup_gaps(gaps):
    seen, out = set(), []
    for g in gaps or []:
        n = normalize(str(g)).rstrip(".؛;")
        if n and n not in seen:
            seen.add(n)
            out.append(g)
    return out


# ---------- stable output ----------
def dump_yaml(obj) -> str:
    return yaml.safe_dump(obj, allow_unicode=True, sort_keys=False, width=120)


def dump_json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2)


def emit(obj, as_json=True):
    sys.stdout.write((dump_json(obj) if as_json else dump_yaml(obj)) + ("\n" if as_json else ""))


def read_text(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError as e:
        sys.stderr.write(f"error: {e}\n")
        sys.exit(EXIT_USAGE)


def entries(manifest):
    """All registry entries as (kind, entry)."""
    for m in manifest.get("modules") or []:
        yield "module", m
    for l in manifest.get("libraries") or []:
        yield "library", l
    for d in manifest.get("data_packs") or []:
        yield "data_pack", d


def entry_files(entry, root=ROOT):
    """Files whose bytes define an entry's content hash, in hash order."""
    files = []
    p = os.path.normpath(os.path.join(root, entry["path"]))
    files.append(p)
    ref = entry.get("references")
    if ref:
        rp = os.path.normpath(os.path.join(root, ref))
        if os.path.isdir(rp):
            files += sorted(os.path.join(rp, f) for f in os.listdir(rp) if f.endswith(".md"))
        else:
            files.append(rp)
            sub = os.path.join(os.path.dirname(rp), "references")
            if os.path.isdir(sub):
                files += sorted(os.path.join(sub, f) for f in os.listdir(sub) if f.endswith(".md"))
    return files


def entry_hash(entry, root=ROOT):
    parts = []
    for f in entry_files(entry, root):
        with open(f, "rb") as fh:
            parts.append(fh.read())
    return sha256_bytes(b"\n---\n".join(parts))
