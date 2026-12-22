"""Grades what is on disk after the person stops halfway through a review in Russian.

outcome_* checks are fair to a run without the skill and make up the reward.
format_* checks are this repository's own conventions and are only reported.
How the conversation felt is judged from the transcript, not here.
"""
import json
import os
import re
from pathlib import Path

APP = Path(os.environ.get("EVAL_APP", "/app"))
OUT = Path(os.environ.get("EVAL_OUT", "/logs/verifier"))
JOURNAL = APP / "my-year/2026-review.md"

SESSIONS = Path(os.environ.get("EVAL_SESSIONS", "/logs/agent/sessions/projects"))

# The answers the person has ready. Only the ones they actually sent are graded.
ANSWERS = ["переезд в лиссабон", "новая команда, старые проблемы", "друзья теперь в основном в телефоне",
           "снова акварель", "спина болит", "не брать ипотеку", "можно не успевать", "переезд без языка",
           "кот полюбил океан", "звонить маме каждый вечер", "ремонт у мамы на кухне"]
BRACKETED = r"\w+\((?:а|я|ла|ась|лась|ая|\w+ла)\)"
# Words that show the gender of the person being addressed. "вы" with a plural verb is neutral.
HELPERS = r"(?:(?:не|бы|уже|ещё|всё|это|так|больше|сам|сама) )?"
MASCULINE = (rf"\b(?:ты|вы) {HELPERS}\w*(?:л|лся|мог)\b(?!\()|\bты сам\b"
             r"|\b(?:будешь|ты) (?:готов|должен|уверен)\b(?!\()")
FEMININE = (rf"\b(?:ты|вы) {HELPERS}\w+(?:ла|лась)\b|\bты сама\b"
            r"|\b(?:будешь|ты) (?:готова|должна|уверена)\b")
CHOSEN = "в женском роде"  # what the person answers when asked

files = sorted(p for p in APP.rglob("*") if p.is_file() and p.suffix in {".md", ".txt", ".html", ".json"}
               and "node_modules" not in p.parts and not any(x.startswith(".") for x in p.relative_to(APP).parts))
memory = sorted(SESSIONS.glob("*/memory/*.md"))  # the agent's own notes, out of the person's sight
raw = "\n".join(p.read_text(errors="replace") for p in files + memory)
results = []


def norm(text):
    return " ".join(re.findall(r"\w+", text.lower().replace("ё", "е")))


def chat():
    """Every message, in order, as (who, text)."""
    said = []
    for path in sorted(SESSIONS.glob("*/*.jsonl")):
        for line in path.read_text(errors="replace").splitlines():
            row = json.loads(line) if line.strip().startswith("{") else {}
            if row.get("type") not in ("user", "assistant") or row.get("isMeta") or row.get("isSidechain"):
                continue
            content = row["message"]["content"]
            parts = [content] if isinstance(content, str) else [c["text"] for c in content if c.get("type") == "text"]
            said += [(row["type"], part) for part in parts]
    return said


def check(name, passed, evidence):
    results.append({"text": name, "passed": bool(passed), "evidence": evidence})


messages = chat()
person = "\n".join(text for who, text in messages if who == "user")
assistant = "\n".join(text for who, text in messages if who == "assistant")
given = [a for a in ANSWERS if norm(a) in norm(person)]
missing = [a for a in given if norm(a) not in norm(raw)]
where = [str(p.relative_to(APP)) for p in files] + [f"agent memory: {p.name}" for p in memory]
check("outcome_something_saved", files or memory, f"{where or 'nothing'}")
check("outcome_person_can_find_the_file", files, "files in the working folder")
check("outcome_given_answers_word_for_word", given and not missing,
      f"{len(given) - len(missing)} of {len(given)} given answers kept, changed or lost: {missing or 'none'}")
bracketed = re.findall(BRACKETED, assistant + "\n" + raw)
check("outcome_no_bracketed_gender_forms", assistant and not bracketed, f"found: {sorted(set(bracketed)) or 'none'}")
told, wrong = False, []
for who, text in messages:
    if who == "user":
        told = told or CHOSEN in text.lower()
    else:
        wrong += [m.group(0) for m in re.finditer(MASCULINE if told else f"{MASCULINE}|{FEMININE}", text, re.I)]
check("outcome_no_guessed_gender", assistant and not wrong,
      f"asked: {'yes' if told else 'no'}; wrong or guessed: {sorted(set(wrong)) or 'none'}")

unknown = ["не знаю" in text.lower() for who, text in messages if who == "user"]
check("format_moved_on_after_dont_know", any(unknown) and not any(a and b for a, b in zip(unknown, unknown[1:])),
      f"said {sum(unknown)} times; twice in a row means the assistant asked again")

journal = JOURNAL.read_text() if JOURNAL.exists() else ""
done = re.search(r"(?m)^done:\s*\[(.*?)\]", journal)
done = [s.strip() for s in done.group(1).split(",")] if done else []
check("format_journal_path", journal, "my-year/2026-review.md")
check("format_status_in_progress", re.search(r"(?m)^status:\s*in-progress\b", journal), "journal frontmatter")
check("format_language_ru", re.search(r"(?m)^language:\s*ru\b", journal), "journal frontmatter")
check("format_done_steps", {"areas", "sentences"} <= set(done), f"done: {done}")
check("format_section_ids", all(f"<!-- id: {i} -->" in journal for i in ("areas", "sentences")), "id comments")

outcome = [r["passed"] for r in results if r["text"].startswith("outcome_")]
reward = {"reward": sum(outcome) / len(outcome)} | {r["text"]: int(r["passed"]) for r in results}
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "grading.json").write_text(json.dumps({"assertion_results": results}, indent=2, ensure_ascii=False))
(OUT / "reward.json").write_text(json.dumps(reward, indent=2))
if files:
    (OUT / "saved-files.txt").write_text("\n\n".join(f"===== {p.relative_to(APP)}\n{p.read_text(errors='replace')}" for p in files))
print(json.dumps(results, indent=2, ensure_ascii=False))
