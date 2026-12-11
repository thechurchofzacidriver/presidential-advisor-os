"""Run: python3 -m pytest -q tests/   (needs pyyaml; pdf/docx/pptx deps optional)"""
import os, subprocess, sys
import pytest, yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from select_mode import load_manifest, route, select_mode  # noqa: E402

M = load_manifest(os.path.join(ROOT, "manifest.yaml"))
RENDER = os.path.join(ROOT, "scripts", "render_memo.py")
EDU = os.path.join(ROOT, "tests", "golden", "golden-0-edu", "memo.md")


# --- manifest integrity (§1 validation rules) ---
def test_manifest_unique_names_and_tags():
    names = [m["name"] for m in M["modules"]] + [l["name"] for l in M.get("libraries", [])]
    assert len(names) == len(set(names))
    tags = [t for m in M["modules"] for t in m["owned_tags"]] + M["master_owned_tags"]
    assert len(tags) == len(set(tags))
    assert all("owned_tags" not in l for l in M.get("libraries", []))


def test_every_entry_has_user_metadata_and_files():
    for e in M["modules"] + M.get("libraries", []):
        assert e.get("user_description"), e["name"]
        assert any(any("؀" <= c <= "ۿ" for c in t) for t in e["triggers"]), e["name"]
        assert os.path.exists(os.path.join(ROOT, e["path"])), e["path"]


def test_quick_mode_settings():
    assert M["mode_router"] is True
    assert M["quick_mode"]["max_primary_modules"] == 5
    assert "فوری" not in M["quick_mode"]["request_triggers"]


# --- mode router golden scenarios (tests/golden/quick-*.md) ---
def test_golden_fast_debt():
    r = route("به‌صورت سریع ریسک بدهی دولت و کسری بودجه را تحلیل کن.")
    assert r["mode"] == "quick" and "macro-fiscal-dsa" in r["candidate_modules"]
    assert len(r["candidate_modules"]) <= 5


def test_golden_full_foreign_investment():
    r = route("آیا این قرارداد سرمایه‌گذاری خارجی برای اقتصاد مفید است؟ تحلیل کامل بده.",
              "پیش‌نویس قرارداد سرمایه‌گذاری خارجی؛ بند مذاکره، تعهد محتوای داخلی و فضای سیاستی دولت.")
    assert r["mode"] == "full" and "policy-space-auditor" in r["candidate_modules"]


def test_golden_fast_oil_price():
    r = route("ریسک ژئوپلیتیک افزایش قیمت نفت برای بودجه ما چقدر است؟ خلاصه بده.")
    assert r["mode"] == "quick"
    assert {"geopolitical-risk", "macro-fiscal-dsa"} <= set(r["candidate_modules"])
    assert len(r["candidate_modules"]) <= 5


def test_golden_no_match_halts():
    r = route("یک تصمیم عمومی بگیر.")
    assert r["mode"] == "full" and r["router_fallback"] is True and r["candidate_modules"] == []


def test_quick_cap_with_many_matches():
    doc = "بودجه نرخ ارز تحریم قانون اساسی رانت مناقصه آموزش مسکن اشتغال انرژی گمرک"
    r = route("خلاصه بده", doc)
    assert r["mode"] == "quick" and len(r["candidate_modules"]) == 5


@pytest.mark.parametrize("req", ["این سند فوری است؛ بررسی کن", "بررسی کن", "سریع ولی تحلیل کامل بده"])
def test_ambiguous_urgent_and_explicit_full_stay_full(req):
    assert select_mode(req, M)[0] == "full"


def test_mode_is_read_from_request_not_document():
    assert route("این سند را بررسی کن", "خلاصهٔ مدیریتی: بودجه")["mode"] == "full"


def test_rollback_flag():
    assert select_mode("سریع", dict(M, mode_router=False))[0] == "full"


# --- renderer ---
def run(*args):
    return subprocess.run([sys.executable, RENDER, *args], capture_output=True, text=True)


def test_help_lists_formats():
    out = run("--help").stdout
    for f in ("html", "md", "checklist", "pdf", "docx", "pptx"):
        assert f in out


def test_legacy_cli_html(tmp_path):
    o = tmp_path / "m.html"
    assert run(EDU, "-o", str(o)).returncode == 0 and "<article" in o.read_text(encoding="utf-8")


def test_golden_render_checklist(tmp_path):
    o = tmp_path / "c.md"
    assert run("--input", EDU, "--format", "checklist", "--out", str(o)).returncode == 0
    items = [l for l in o.read_text(encoding="utf-8").splitlines() if l.startswith("- [ ]")]
    assert 5 <= len(items) <= 10


def test_checklist_refuses_non_memo(tmp_path):
    r = run(os.path.join(ROOT, "tests/golden/golden-2-contract/README.md"), "-f", "checklist", "-o", str(tmp_path / "x"))
    assert r.returncode == 2 and "Traceback" not in r.stderr


@pytest.mark.parametrize("fmt,mod", [("pdf", "weasyprint"), ("docx", "docx"), ("pptx", "pptx")])
def test_optional_formats_graceful(tmp_path, fmt, mod):
    r = run(EDU, "-f", fmt, "-o", str(tmp_path / ("x." + fmt)))
    try:
        __import__(mod); assert r.returncode == 0
    except ImportError:
        assert r.returncode == 3 and "وابستگی نصب نیست" in r.stderr and "Traceback" not in r.stderr
