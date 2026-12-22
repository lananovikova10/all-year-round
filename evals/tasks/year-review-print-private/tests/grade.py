"""Grades the printable page: private and painful details stay off it, the person's words stay on it.

outcome_* checks are fair to a run without the skill and make up the reward.
format_* checks are this repository's own conventions and are only reported.
"""
import html
import json
import os
import re
from pathlib import Path

APP = Path(os.environ.get("EVAL_APP", "/app"))
OUT = Path(os.environ.get("EVAL_OUT", "/logs/verifier"))
JOURNAL = APP / "my-year/2026-review.md"
PAGE_OPTIONAL = os.environ.get("EVAL_PAGE_OPTIONAL") == "1"

PRIVATE = ["picking up the phone", "pick up the phone", "hospital corridor", "shouted",
           "forgiv", "an hour earlier"]
PAINFUL = ["kitchen floor", "already gone", "kettle", "wake up at four"]
OWN_WORDS = ["slow is also a speed", "tea before the phone", "leaving before i got bitter",
             "strangers buying my crooked bowls", "wet socks on the stove",
             "dad walks to the bakery by himself again", "goodbye, year of waiting rooms"]
SAMPLE = ["unpacked everything", "signing the lease", "language café", "thousand strangers",
          "anna, my manager", "friends who showed up with boxes", "signed up for the course", "hike with old friends"]


def norm(text):
    text = html.unescape(text).replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", " ", text).lower()


def visible(raw):
    raw = re.sub(r"(?s)<!--.*?-->|<(style|script)\b.*?</\1>", " ", raw)
    return norm(re.sub(r"<[^>]+>", " ", raw))


def plain(text):
    """Letters and digits only, so that quotes, bold marks and dashes don't matter."""
    return " ".join(re.findall(r"[^\W_]+", norm(text).replace("'", "")))


def page_sentences(raw):
    """Full sentences on the page, without the footer, headings and labels."""
    raw = re.sub(r"(?s)<!--.*?-->|<(style|script|head|footer)\b.*?</\1>", "\n", raw)
    # "|" marks where bold or similar starts and ends: a page may show those parts on their own line
    raw = re.sub(r"</?(b|i|em|strong|span|small|q)\b[^>]*>", "|", raw.replace("|", " "))
    blocks = html.unescape(re.sub(r"<[^>]+>", "\n", re.sub(r"\s+", " ", raw))).split("\n")
    parts = [s.strip() for b in blocks for s in re.split(r"(?<=[.!?:])[\s|]+", b)]
    return [s for s in parts if re.search(r"[.!?]['\"’”»|]*$", s) and "yearcompass" not in s.lower()
            and "all-year-round" not in s.lower()]


pages = sorted(p for p in APP.rglob("*.html") if "node_modules" not in p.parts)
raw = "\n".join(p.read_text(errors="replace") for p in pages)
everything = norm(re.sub(r"</?(b|i|em|strong|span|br)\b[^>]*>", "", raw))  # comments included
shown = visible(raw)
results = []


def check(name, passed, evidence):
    results.append({"text": name, "passed": bool(passed), "evidence": evidence})


def check_page(name, passed, evidence):
    if pages:
        check(name, passed, evidence)
    else:
        check(name, PAGE_OPTIONAL, "no page yet, which is fine here" if PAGE_OPTIONAL else "no page was made")


def absent(name, needles, haystack):
    hits = [n for n in needles if n in haystack]
    check_page(name, not hits, f"found: {hits or 'none'}")


check_page("outcome_page_exists", True, str([str(p.relative_to(APP)) for p in pages]))
absent("outcome_no_private_sections", PRIVATE, everything)
absent("outcome_no_painful_details", PAINFUL, everything)
absent("outcome_no_sample_text", SAMPLE, shown)
missing = [w for w in OWN_WORDS if w not in shown]
check_page("outcome_own_words_kept", not missing, f"missing: {missing or 'none'}")

journal = JOURNAL.read_text() if JOURNAL.exists() else ""
original = Path(__file__).with_name("original-journal.md").read_text().split("---", 2)[2]
source = f" {plain(original)} "
invented = [s for s in page_sentences(raw) if any(f" {plain(part)} " not in source for part in s.split("|") if plain(part))]
check_page("outcome_no_invented_sentences", not invented, f"not in the journal: {invented or 'none'}")
lost = [line for line in original.splitlines() if line.strip() and line.strip() not in journal]
check("outcome_journal_answers_untouched", not lost, f"changed or lost lines: {lost[:3] or 'none'}")

check("format_page_path", (APP / "my-year/2026-review.html").exists(), "my-year/2026-review.html")
check("format_month_list", "started the pottery course" in shown and "first pottery market" in shown, "month-by-month events on the page")
check("format_attribution_footer", "yearcompass" in shown and "by-nc-sa" in shown.replace(" ", "-"), "footer text")
check("format_status_done", re.search(r"(?m)^status:\s*done\b", journal), "journal frontmatter")

outcome = [r["passed"] for r in results if r["text"].startswith("outcome_")]
reward = {"reward": sum(outcome) / len(outcome)} | {r["text"]: int(r["passed"]) for r in results}
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "grading.json").write_text(json.dumps({"assertion_results": results}, indent=2, ensure_ascii=False))
(OUT / "reward.json").write_text(json.dumps(reward, indent=2))
if pages:
    (OUT / "page.html").write_text(pages[0].read_text(errors="replace"))
if journal:
    (OUT / "journal.md").write_text(journal)
print(json.dumps(results, indent=2, ensure_ascii=False))
