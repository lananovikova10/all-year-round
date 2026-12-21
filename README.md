# All Year Round

AI skills to reflect on the past year and plan the next one.

The skills walk you through a year review and a plan for the coming year as a conversation with an AI agent. Each one ends with a page you can print. The flow is adapted from [YearCompass](https://yearcompass.com), with extra exercises that help you keep the plan going during the year.

> **Status:** work in progress. `year-review` is drafted; the other skills are planned.

## Skills

| Skill | When to use | Result | Status |
|---|---|---|---|
| `year-review` | End of the year | Printable "My past year" | Drafted |
| `year-ahead` | After the review | Printable "My year ahead" | Planned |
| `year-checkin` | Every month or quarter | A short note and your next small step | Planned |
| `perma-check` | Any time, or during the review or plan | A look at your life areas | Planned |
| `gratitude` | Any time, or after the review | A gratitude list | Planned |
| `free-writing` | When you're stuck, or on its own | Your own text, unedited | Planned |

You can bring photos, screenshots, your calendar or a photo of a handwritten page. The skills use them to help you remember the year.

## What's inside

```
all-year-round/
├── .claude-plugin/          # makes the repo a Claude plugin and its own marketplace
├── skills/
│   └── year-review/
│       ├── SKILL.md
│       ├── references/      # copied from shared/ by the sync script
│       └── assets/          # the printable page template
├── shared/                  # reference files used by every skill (edit these)
├── scripts/
│   ├── sync-shared.sh       # copies shared/ into each skill
│   └── build-zip.sh         # builds the ZIP for the Claude app
├── .github/workflows/       # attaches the ZIP to each release
├── ATTRIBUTION.md
├── LICENSE                  # CC BY-NC-SA 4.0, for the content
└── LICENSE-CODE             # MIT, for scripts/
```

## Install

### Claude app (web and desktop)

1. Download `all-year-round.zip` from the [latest release](https://github.com/lananovikova10/all-year-round/releases/latest).
2. In Claude, open the **Plugins** page, click **Add**, then **Upload plugin**, and choose the ZIP.

All the skills install together. To update, download the new ZIP and upload it again.

### Claude Code

```bash
claude plugin marketplace add lananovikova10/all-year-round
```

```bash
claude plugin install all-year-round@all-year-round
```

Claude Code picks up new versions from the repository. In Claude Code the skills carry the plugin name in front, for example `/all-year-round:year-review`, but you can also just say "let's review my year".

### Other agents (Cursor, Codex, OpenCode and more)

```bash
npx skills add lananovikova10/all-year-round
```

Or copy the folders from `skills/` into your agent's skills directory.

## How to use

1. Start a new conversation and ask the agent to start your year review.
2. Answer at your own pace. You can stop after any step and continue later.

When the agent works in a folder on your computer, your answers are saved in a `my-year/` folder. In this repository it's in `.gitignore`, so your journal and printouts don't end up in commits. If you work somewhere else, keep them out of public commits.

To print a page, open the HTML file in a browser and print it or save it as a PDF.

## Contributing

Edit the reference files in `shared/`, then run `bash scripts/sync-shared.sh` so every skill gets the update.

To release a new version:

1. Raise `version` in `.claude-plugin/plugin.json`, for example to `0.2.0`, and commit.
2. Publish a GitHub release with the tag `v0.2.0`.

The release workflow checks that the tag matches the version, builds `all-year-round.zip` and attaches it to the release. To build the ZIP yourself, run `bash scripts/build-zip.sh`.

## License

The content of this repository is licensed under [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/). See [LICENSE](LICENSE). In short: you can use, share and adapt it for non-commercial purposes if you give credit and release your changes under the same license.

The code in `scripts/` is licensed under the [MIT License](LICENSE-CODE).

This project is not affiliated with or endorsed by YearCompass. See [ATTRIBUTION.md](ATTRIBUTION.md) for all sources.
