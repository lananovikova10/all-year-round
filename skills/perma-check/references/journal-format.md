# Journal format

Every skill in this repository saves the person's answers to a plain markdown file, the **journal**. The journal is how the skills pass work to each other (the year-ahead plan reads the review) and how a person can stop and come back later.

## Where the journal lives

- **If you can write files:** use a folder named `my-year/` in the current working directory, unless the person names another place. Tell them the path once, the first time you create it.
- **If you cannot write files** (for example, a chat app without file tools): keep the journal in the conversation. At the end of the session, and whenever the person wants to pause, give the whole journal as one markdown block they can copy or download. When they come back, ask them to paste or attach it.

## Files

| File | Written by | Contents |
|---|---|---|
| `my-year/<year>-review.md` | `year-review` | Reflection on the year that is ending, for example `2026-review.md` |
| `my-year/<year>-plan.md` | `year-ahead` | Plan for the coming year, for example `2027-plan.md` |
| `my-year/checkins/<YYYY-MM-DD>.md` | `year-checkin` | One file per check-in |
| `my-year/perma/<YYYY-MM-DD>.md` | `perma-check` | Ratings and notes on life areas, one file per check |
| `my-year/gratitude/<YYYY-MM-DD>.md` | `gratitude` | One file per gratitude list |
| `my-year/free-writing/<YYYY-MM-DD>.md` | `free-writing` | One file per text written on its own, outside another skill |
| the same path with `.html` | `year-review`, `year-ahead`, `year-checkin`, `gratitude` | The printable page |

If a file for that date already exists and is finished, add a number: `2027-03-31-2.md`.

Materials the person shares (photos, screenshots, notes) stay where they are. The journal records the file name and what the person said about it. Copy a file into `my-year/materials/` only when the printable page needs it and the original is outside the folder.

## Structure

A journal file has YAML frontmatter and one `##` section per step. Section headings are written in the person's language; the `<!-- id: ... -->` comment after each heading is always in English, so other skills can find sections in any language. A skill may add its own fields to the frontmatter; its `SKILL.md` lists them.

```markdown
---
type: review            # review | plan | checkin | perma | gratitude | free-writing
year: 2026              # dated files use `date: 2027-03-31` instead
language: ru            # language the person answers in
address: feminine       # feminine | masculine | neutral; only if the language marks gender
status: in-progress     # in-progress | done
started: 2026-12-27
updated: 2026-12-28
done: [arrive, materials, areas, sentences]
skipped: []
private: [forgiveness]  # sections left out of the printable page
---

## Чем был мой год
<!-- id: areas -->

**Личная жизнь, семья:** Переехали в новую квартиру...
```

## Writing rules

1. **Save every answer before you reply to it**, also in the middle of a step that takes several messages. Update the section and `updated`; add the step to `done` only when it is finished. A person who closes the chat halfway loses nothing. Say that something is saved or written down only after the file is written.
2. **Keep the person's own words.** Fix obvious typos only. Do not polish, summarise or rewrite their answers into nicer prose; the journal is theirs.
3. **Mark skipped steps.** Add the step id to `skipped` and write `_Skipped_` under its heading, so a later session knows not to ask again unless the person wants to.
4. **Mark private steps.** Steps the person does not want on the printable page go into `private`. The section stays in the journal. Another skill may read a private section for context, but must not quote it or bring it up unless the person does.
5. **Materials** go in their own section with the id `materials`: one bullet per item with the file name, what it shows, and what the person said about it.

## Resuming

At the start of every session, look for an existing journal for the same type and year. For dated files, look at the newest one: if it is `in-progress`, offer to continue it or start a new one; if it is `done`, start a new one.

- **If one exists with `status: in-progress`:** tell the person which steps are done and offer to continue from the first step that is neither in `done` nor in `skipped`. If that step already has some answers, ask only for the missing ones. Read the earlier sections before you continue, so you do not ask for things they already told you.
- **If a review or plan exists with `status: done`:** ask whether they want to look at it, add to it, or start over. Never overwrite a finished journal without a clear yes.
