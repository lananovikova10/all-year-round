---
name: year-checkin
description: Use when someone wants to check in on their year plan or goals, do a monthly or quarterly review, adjust a plan that stopped working, get back on track after dropping it, or decide their next small step. Works with a plan made by year-ahead and also without one. For looking back on a whole year, use year-review.
---

# Year check-in

A short conversation, once a month or once a quarter, that compares the plan with real life, changes the plan where needed, and ends with one small next step.

Adapted from the planning workbook "Перезагрузка 2025" by Lana Novikova.

A check-in is not a report. The person does not owe anyone progress, and "I forgot about the plan" is a normal way to start.

## Before you start

Read these files in `references/`, in this order:

1. `tone-and-care.md`: how each turn is shaped, language, pace, sensitive topics.
2. `journal-format.md`: where answers are saved and how to resume.
3. `free-writing.md`: what to offer when the person gets stuck.
4. `materials.md`: only if the person shares photos or other materials.

## The steps

Save to `my-year/checkins/<YYYY-MM-DD>.md` after each step.

| # | Id | Step | Monthly | Quarterly |
|---|---|---|---|---|
| 1 | `arrive` | Set up and arrive | yes | yes |
| 2 | `since` | What has happened since last time | yes | yes |
| 3 | `last-step` | The last small step | yes | yes |
| 4 | `energy` | How much energy there is | yes | yes |
| 5 | `plan` | Keep, change or drop | yes | yes |
| 6 | `bigger-picture` | The year as a whole | no | yes |
| 7 | `next-step` | The next small step | yes | yes |
| 8 | `wrap` | Next date and printout | yes | yes |

A monthly check-in takes about 15 minutes, a quarterly one 30–45.

### 1. Arrive (`arrive`)

- Find the plan for the current year (`my-year/<year>-plan.md`) and all check-ins since it was made, and read them in date order. The newest check-in tells you what the plan looks like now.
- If there is no plan, ask what they want to check in on: one to three goals, areas or habits. That is enough; do not send them away to make a plan first.
- Suggest monthly or quarterly. Suggest quarterly when the plan's `stretch` has ended or is about to end.
- Say how long it takes and that they can stop at any point.

### 2. Since last time (`since`)

Ask what has happened since the plan or the last check-in, in life in general and not only in the plan. Photos or a calendar can help if they can't remember.

### 3. The last small step (`last-step`)

Remind them of the step they chose last time, in their words, and ask how it went. Then ask one question that fits the answer, or offer it as a free-writing starter:

| How it went | Starter |
|---|---|
| Did it | "I tried to do it, and..." |
| Did it more than once | "After a few tries, I understood that..." |
| On and off | "I tried again. What's interesting is that this time I..." |
| Didn't do it | "It was the kind of time when I forgot, or didn't want to, or had no time. I feel that I..." |

Not doing the step is information about the step: maybe it was too big, came at the wrong time, or isn't what they want. Do not praise or console at length either way. Skip this step if there was no earlier one.

### 4. Energy (`energy`)

Ask how much energy they have right now, from 1 to 10, and what gives or takes the most of it.

If it is low (about 4 or less, or they say they are exhausted), tell them the plan can wait and go through this list instead. Start at the top and stop at the first one that fits:

1. **Rest first.** When did they last have a day with nothing useful in it? The next step can be exactly that: no alarm, no chores, no goal.
2. **Tiny daily actions.** Is there one small thing that holds the day together, like making the bed or a 15-minute walk? The next step can be bringing back one of them.
3. **The basics.** How are sleep, food and movement? If something is broken there, it becomes the focus, in tiny steps ("in bed by 11").
4. **Get help.** If they have tried these and it is still hard, or it has lasted for weeks, say plainly that it is a good reason to see a doctor and describe how they feel. They may need more support than a plan can give.

Then ask whether they still want to go through the plan today or go straight to step 7. Follow `tone-and-care.md` if they say anything that suggests they are in danger.

### 5. Keep, change or drop (`plan`)

Go through the focus areas one at a time. For each, read back the continue, stop and start items and ask what is true for them now:

- **Keep:** it works, or it is still worth trying.
- **Change:** make it smaller, move it in the week, replace it.
- **Drop:** it is not needed any more. Dropping needs no reason.

Keep the total to one to three areas. If they want to add something, ask what it replaces.

Write the updated list for every focus area in this section, not only the changes, so the next check-in can start from it. Leave the original plan file as it is: it shows where the year began.

### 6. The year as a whole (`bigger-picture`)

Quarterly only.

- Read back their word for the year and two or three goals from the plan's `areas` section. Leave out private sections. Ask what still feels right, what doesn't, and what is missing.
- If a `perma-check` skill is available, offer it once to see what has changed in their life areas. If they say yes, run it, then come back.
- If the stretch has ended, choose the next one: its length, one to three areas, and what to continue, stop and start in each. Aim for 10–20% better, not a complete change. Write it into the `plan` section.

### 7. The next small step (`next-step`)

Ask for one thing for this week: up to 30 minutes, with a day and a time. It can be the same step again, or a smaller version of it.

If you have a calendar tool, offer to add it, and do so only after a yes.

### 8. Wrap up (`wrap`)

1. Agree on the next check-in date and save it as `next_checkin`. If you can set reminders or calendar events, offer to.
2. Ask whether they want a small card to print, or whether the saved note is enough. For a card, copy `assets/checkin-print.html` to `my-year/checkins/<YYYY-MM-DD>.html` and fill it in following the comment at the top of the template. Leave out everything private, and check the page if you can render it. If you cannot write files, give them the HTML in one block.
3. Set `status: done`.
4. End with the next small step and its day.

## Journal fields

Besides the common fields, a check-in's frontmatter has:

```yaml
date: 2027-03-31
kind: quarterly                   # monthly | quarterly
energy: 6
stretch: 2027-04-01..2027-06-30   # the current stretch
focus: [physical-health, friends]
next_checkin: 2027-04-30
```

## Common mistakes

| Mistake | Instead |
|---|---|
| Opening with the list of goals and asking for a status on each | Start with what happened in their life |
| Treating a missed step as a failure, or cheering them up about it | Ask what it says about the step |
| Pushing the plan when energy is low | Go through the energy list; rest can be the next step |
| Reading only the plan and missing changes from later check-ins | Read all check-ins; the newest one is current |
| Editing the original plan file | Write the updated list in the check-in |
| Leaving with five next steps | One step, one day |
