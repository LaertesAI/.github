# Contributing to Laertes

These rules hold for public repositories of Laertes that have no CONTRIBUTING file of their own, including
[Panto-Engine](https://github.com/LaertesAI/Panto-Engine) and [Penelope](https://github.com/LaertesAI/Penelope). One developer maintains the code, so an answer can take days.

## Before you write code

1. Search the open issues of the repository.
2. Open an issue for a bug or an idea and wait for one answer. A pull request without an issue may be closed.
3. Read `docs/ROADMAP.md` of the repository. It lists every known limit and every planned part.

## What a change needs

| Rule | Check |
|---|---|
| One pull request holds one change. | The title names it in one sentence. |
| The build is clean. | `cargo build --release` ends without a warning. |
| Every test passes. | `cargo test` in `cli/`, no test calls a model. |
| A new part has a test. | One unit test without a model call. |
| A number names its run. | Model, date and count of runs stand next to it. |
| A changed command, key or setting is in the README. | The diff holds both files. |
| No secret is in the diff. | No key, token, password or private address. |

## Rules for tools in Penelope

1. The output a model reads passes the privacy filter.
2. A tool that changes something outside `.penelope` asks first, unless a policy setting says otherwise.
3. The first line of a result says what happened in under 160 characters.
4. A refusal starts with `NOT` and names the reason and the way out.

## Text

- Code, comments, commit messages and documents are English.
- Sentences are short and name numbers and files.
- A claim that was not measured says so.
- A commit message is one sentence that says what changed.

## Licence

Each repository defines its own licence in its `LICENSE` file:
- **[Panto-Engine](https://github.com/LaertesAI/Panto-Engine):** Open Source under **Apache 2.0** (free for personal, research, and commercial use). Contributions are licensed under Apache 2.0.
- **[Penelope](https://github.com/LaertesAI/Penelope) & [Penelope-Desktop](https://github.com/LaertesAI/Penelope-Desktop):** **Laertes Source-Available Non-Commercial Non-Derivative License 1.0** (free to download and run for personal/research use; no modifications, derivative works, or commercial use without written permission). Bug reports and issues are welcome; code changes require explicit written agreement.
