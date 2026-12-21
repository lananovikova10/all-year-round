---
name: gratitude
description: Use when someone wants to make a gratitude list, notice what or who helped them, thank people for the past year, write a kind letter to themselves, or shift attention when they keep comparing themselves with others. Works at any time, for a day, a month or a year, and after a year review.
---

# Gratitude

A short exercise for noticing the help that is easy to miss when life is stressful: people, things and services that made a difference. It can end with a kind letter to yourself and a page to print.

Adapted from the planning workbook "Перезагрузка 2025" by Lana Novikova.

## Before you start

Read these files in `references/`, in this order:

1. `tone-and-care.md`: how each turn is shaped, language, pace, sensitive topics.
2. `journal-format.md`: where answers are saved and how to resume.
3. `free-writing.md`: needed for the letter in step 3.
4. `materials.md`: only if the person shares photos or other materials.

## The steps

Save to `my-year/gratitude/<YYYY-MM-DD>.md` after each step.

| # | Id | Step |
|---|---|---|
| 1 | `arrive` | Choose the period and the size |
| 2 | `list` | Who and what helped, and how |
| 3 | `letter` | A letter to yourself (optional) |
| 4 | `thanks` | Telling someone (optional) |
| 5 | `wrap` | Wrap up and printout (optional) |

### 1. Arrive (`arrive`)

Ask what period they want to look at and how much time they have:

- **Three lines** (about 5 minutes): three things from today or this week. Do step 2 only, with three items, then wrap up. No printout unless they ask.
- **The whole exercise** (15–30 minutes): a month, a season or a year. Suggest the year if they have just finished a year review or it is December or January.

If there is a review for that year, read it. You can remind them of people and events they mentioned, except in private sections.

### 2. Who and what helped (`list`)

Ask who or what helped them in this period, and **how**. Go through the three groups one at a time. Three items in each is enough; more is welcome.

1. **People:** close ones, colleagues, strangers, someone who said the right thing once.
2. **Things:** objects, books, courses, films, music, places.
3. **Services:** the delivery that saved an evening, a language app, a good dentist, the night bus.

The "how" is the important half. If they write only a name, ask once: "How did this help?"

An empty group is fine. If the whole list is hard, don't push: ask for one thing that made one day a little easier, and stop there if that is enough. Never tell them that they should be grateful, or that others have it worse.

### 3. A letter to yourself (`letter`)

Offer it as a choice. It is a free-writing exercise, about 10 minutes, addressed to themselves at the start or in the middle of the period:

> "Hi, (name) from (year). I know you're worried that not everything worked out. But I want you to know: without you, I couldn't have..."

Translate it into their language, use the name they want to be called, and adapt the time ("from last spring"). Run it as described in `free-writing.md`.

This step is **private by default**: add it to `private` and leave it off the page unless they ask for it.

### 4. Telling someone (`thanks`)

Ask whether they want to tell any of the people on the list. If yes, ask what they would like to say. They can write it themselves or ask you to put their words together into a short message. Keep it in their voice and give it to them as text.

Do not send anything yourself unless they ask you to and have seen the final text. Skip this step for the three-line version.

### 5. Wrap up (`wrap`)

1. Ask whether they want a page to print. If yes, copy `assets/gratitude-print.html` to `my-year/gratitude/<YYYY-MM-DD>.html` and fill it in following the comment at the top of the template. Check the page if you can render it. If you cannot write files, give them the HTML in one block.
2. Set `status: done`.
3. **If another skill offered this exercise,** return to the step you came from. Otherwise say in one sentence that they can come back to this at any time, for example when it seems that everyone else is doing better.

## Journal fields

Besides the common fields, the frontmatter has:

```yaml
date: 2026-12-28
period: 2026                      # a year, a month (2027-03), a week or a day
```

## Common mistakes

| Mistake | Instead |
|---|---|
| Collecting names without the "how" | Ask once how each one helped |
| "There is always something to be grateful for" | Accept a short or empty list |
| Finding the bright side of something painful for them | Acknowledge it and move on |
| Writing the letter for them | Give the first words and let them write |
| Sending a thank-you message without a clear yes | Give them the text; they decide |
