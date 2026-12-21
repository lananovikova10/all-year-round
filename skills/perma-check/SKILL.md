---
name: perma-check
description: Use when someone wants to look at how the areas of their life are doing, rate their wellbeing, find out which area needs attention or what is draining them, do a wheel-of-life style exercise or a PERMA check. Works at any time of year, and as a step inside year-review, year-ahead or year-checkin.
---

# PERMA check

The person rates nine areas of their life, looks closer at the ones they choose, and ends with a few ideas that can go into their plan.

The areas come from the PERMA model by Martin Seligman and its extension PERMA+4. The questions are adapted from the planning workbook "Перезагрузка 2025" by Lana Novikova.

The ratings are a snapshot of how the person feels today. This is not a psychological test: do not add the numbers up, compare them with other people, or draw conclusions about the person's health from them.

## Before you start

Read these files in `references/`, in this order:

1. `tone-and-care.md`: how each turn is shaped, language, pace, sensitive topics.
2. `journal-format.md`: where answers are saved and how to resume.
3. `perma-areas.md`: what each area means, with examples.
4. `free-writing.md`: what to offer when the person gets stuck.

## The steps

Save to `my-year/perma/<YYYY-MM-DD>.md` after each step, also when another skill started the check.

| # | Id | Step | Quick | Full |
|---|---|---|---|---|
| 1 | `arrive` | Set up and arrive | yes | yes |
| 2 | `ratings` | Rate each area from 1 to 10 | yes | yes |
| 3 | `closer-look` | A closer look at the chosen areas | no | yes |
| 4 | `what-i-have` | What they have and what works | no | yes |
| 5 | `ideas` | Ideas for change | one idea | yes |
| 6 | `wrap` | Wrap up | yes | yes |

Quick takes about 10 minutes, full 30–60.

### 1. Arrive (`arrive`)

- Ask whether they want the quick or the full version. Inside another skill, suggest the quick one.
- Look for an earlier check in `my-year/perma/`. If there is one, tell them you will compare at the end, not before, so the old numbers don't influence the new ones.
- If there is a review for the past year, read it. It helps with examples in step 3.

### 2. Ratings (`ratings`)

Explain the scale: 1 means "this area is not working for me at all", 10 means "I have everything I need here". They rate how satisfied they are, not how well they think they should be doing.

Go through the nine areas in groups of three, each with a one-line description in everyday words (see `perma-areas.md`). A number is enough; a comment is welcome.

1. Positive emotions, engagement, relationships
2. Meaning, accomplishment, physical health
3. Mindset, environment, economic security

Then ask whether an area that matters to them is missing. They can add up to three of their own, for example creativity or faith.

Show all ratings in one small table. Ask what they notice **before** you say anything about it. If there is an earlier check, add its numbers as a second column and ask what changed.

### 3. A closer look (`closer-look`)

Ask which one to three areas they want to look at. The lowest number is not always the most important one: let them choose.

For each area, ask one at a time:

- What did you put into this area lately: time, money, effort?
- How well did that cover what you need here?
- What do you know now about how much you need, and what works for you?

If the review or the conversation has something that fits, offer it as an example: "You mentioned the monthly dinners. Do they belong here?"

After the last area, offer one of these for free writing, if they want to go deeper:

- "It seems it was important for me to invest in..., even if..."
- "Looking at this table, the things that may be wearing me out are..."

### 4. What I have and what works (`what-i-have`)

For the same areas, ask:

- **What do you already have** that helps here? People, knowledge, past experience, savings, services, things.
- **What works almost every time?** Which actions give the most energy for the least effort?

If nothing comes to mind, offer this: walk around for five minutes, collect five to seven things that catch your eye, put them in front of you, and write for five minutes starting with "If each of these things were a metaphor for something I have, then...". They can also send a photo of the things.

### 5. Ideas (`ideas`)

For each chosen area, ask for ideas in any of these forms:

- I will stop using ... to get ..., and start ...
- I will keep ...
- I will find out whether ... works for me

In the quick version, ask only one question: "If one area could get a little better in the next month, which one, and what would help?"

These are ideas, not commitments. Do not ask for deadlines.

### 6. Wrap up (`wrap`)

- **Inside another skill:** add a link to this file in that skill's journal, name the areas they chose and the ideas in one or two sentences, and return to the step you came from.
- **On its own:** ask whether they want one small step for this week (up to 30 minutes, with a day) and save it. If there is a plan for this year, say that the ideas can go into it at the next check-in with `year-checkin`; if there isn't, that `year-ahead` can use them.
- Set `status: done`.

There is no printable page. If they ask for one, give them the table and ideas as short text they can print.

## Journal fields

Besides the common fields, the frontmatter has:

```yaml
date: 2027-01-03
version: quick                    # quick | full
ratings:
  positive-emotions: 7
  engagement: 6
  relationships: 8
  meaning: 6
  accomplishment: 7
  physical-health: 4
  mindset: 6
  environment: 5
  economic-security: 6
  creativity: 3                   # added by the person
chosen: [physical-health]
```

Leave out areas the person did not rate.

## Common mistakes

| Mistake | Instead |
|---|---|
| Asking about all nine areas in depth | One to three areas, chosen by the person |
| An average or a total score | Show the ratings side by side, nothing more |
| "Your health is only 4, let's fix that" | Ask what they notice and which area they choose |
| Naming burnout, depression or any other condition | Keep to their words; follow `tone-and-care.md` if they describe ongoing distress |
| Showing old ratings before the new ones | Compare afterwards |
