<p align="center"><img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/weave.png" alt="Penelope sits at her loom. The cloth that leaves it is the history of the repository Penelope: one thread per file, one bright knot per change." width="100%"></p>

<p align="center"><sub>Penelope weaves a cloth for Laertes. This one is her own history. A thread is one of the 214 Rust files of 22 December, a bright knot is a commit that changed it: 532 commits from 23 November to 22 December 2026. <a href="https://github.com/LaertesAI/.github/blob/main/profile/weave.py">weave.py</a> draws it from the public repository.</sub></p>

# Laertes

Laertes builds a harness for AI agents, and small models for the jobs inside it. A harness is the program between you and a language model: it runs the tools, asks before something changes, keeps the memory and writes the bill.

## Public today

**[Penelope](https://github.com/LaertesAI/Penelope)** is that harness for the terminal, written in Rust. It works with your `claude` login, with the API key of a provider, or with a model on your own computer. Rules and a cheaper model shorten long outputs, and a filter masks secrets in known formats before a model sees them. You can read and build version 0.13.5 today. The program needs a Laertes account and stays locked until its first release. It is free for personal use, teaching and non-commercial research.

**[laertes-search](https://github.com/LaertesAI/laertes-search)** is an MCP server. Your agent asks arXiv, GitHub, crates.io, Wikipedia and more with one call and gets ranked excerpts with their addresses. It needs no login, no API key and no model. MIT licence.

## Measured against Claude Code

Both sides got the same tasks with hidden checks, three rounds each. Euros are computed for one round with one formula for both sides, from the tokens and the list prices.

| Tasks | Claude Code | Penelope | Raw data |
|---|---|---|---|
| 10 hard tasks, Sonnet on both sides | 28 of 30 solved, 0.770 € | 30 of 30 solved, 0.298 € | [17 Dec 2026](https://github.com/LaertesAI/Penelope/blob/main/docs/bench/2026-12-17-claude-vs-penelope.jsonl) |
| 15 tasks from SWE-bench Lite, Sonnet on both sides | 41 of 45 solved, 1.878 € | 41 of 45 solved, 1.270 € | [17 Dec 2026](https://github.com/LaertesAI/Penelope/blob/main/docs/bench/2026-12-17-swebench-lite-claude-vs-penelope.jsonl) |
| 8 small programs from nothing. In Penelope Haiku works and Sonnet checks | 23 of 24 solved, 1.631 € | 23 of 24 solved, 0.425 € | [Claude Code, 17 Dec](https://github.com/LaertesAI/Penelope/blob/main/docs/bench/2026-12-18-newbuild-twp-haiku-sonnet.jsonl), [Penelope, 18 Dec 2026](https://github.com/LaertesAI/Penelope/blob/main/docs/bench/2026-12-18-newbuild-twp9.jsonl) |

The sets are small, so one or two solved tasks more prove nothing. Penelope needed 18 % more time on the 10 hard tasks. The setup of the last row changed after a review and has not been measured again. [RESEARCH.md](https://github.com/LaertesAI/Penelope/blob/main/docs/RESEARCH.md) lists every run, including the ones that failed.

## Eight jobs, eight small models

No model is published yet. Penelope has a place for most of these jobs already. Until the small model is ready, something else does the work.

| Model | Job, and who does it today | Model | Job, and who does it today |
|---|---|---|---|
| <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/nostos.png" alt="Nostos, tool calling" width="190"> | Tool calls. Today a cheap general model, Nostos is in training. | <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/utis.png" alt="Utis, privacy and PII detection" width="190"> | Finding secrets and personal data. Today fixed rules. |
| <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/tiresias.png" alt="Tiresias, router and decisions" width="190"> | Choosing the model for a request. Today fixed rules. | <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/aiolos.png" alt="Aiolos, compression and summaries" width="190"> | Shortening long output. Today a cheap general model. |
| <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/argos.png" alt="Argos, judge and scoring" width="190"> | Judging an answer. Today a cheap general model. | <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/telemach.png" alt="Telemach, coding and agents" width="190"> | Writing code. Today the main model you choose. |
| <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/klea.png" alt="Klea, data filter" width="190"> | Filtering training data. Not in use yet. | <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/proteus.png" alt="Proteus, ML engineering and MoE conversion" width="190"> | Planning training runs. Not in use yet. |

Runs and data of people who use Penelope never go into the training of these models.

## Not public yet

- **Penelope Desktop** is the same core in a window. It is locked until the first release as well.
- **Panto** trains the small models.
- **ScreenCodec Protocol** gives a model a web page as structured text in place of a picture.

## Take part

A bug or an idea goes into the [issues of Penelope](https://github.com/LaertesAI/Penelope/issues/new/choose). A pull request is welcome in [laertes-search](https://github.com/LaertesAI/laertes-search). The licence of Penelope asks for an agreement before a change, see [CONTRIBUTING.md](https://github.com/LaertesAI/.github/blob/main/CONTRIBUTING.md). A weakness goes to a [private report](https://github.com/LaertesAI/.github/blob/main/SECURITY.md).

<sub>The names come from the Odyssey. By day Penelope weaves a shroud for Laertes, at night she undoes part of it. <code>penelope memory unravel</code> does that with the newest notes.</sub>
