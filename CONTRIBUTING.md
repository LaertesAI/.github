# Contributing to Laertes

These rules hold for the public repositories of Laertes that have no CONTRIBUTING file of their own. One developer
maintains the code, so an answer can take days.

| Repository | Licence | What you can send |
|---|---|---|
| [laertes-search](https://github.com/LaertesAI/laertes-search) | MIT | issues and pull requests. Your change is under MIT too. |
| [Penelope](https://github.com/LaertesAI/Penelope) | Laertes Source-Available Non-Commercial Non-Derivative License 1.0 | issues. The licence allows no changed versions, so a pull request needs a written yes in its issue first. |

## Before you write code

1. Search the open issues of the repository.
2. Open an issue for a bug or an idea and wait for an answer. A pull request without an issue may be closed.
3. For Penelope read [`docs/ROADMAP.md`](https://github.com/LaertesAI/Penelope/blob/main/docs/ROADMAP.md). It lists the known limits and the planned parts.

## What a change needs

| Rule | Check |
|---|---|
| One pull request holds one change. | The title names it in one sentence. |
| The build is clean. | `cargo build --release` and `cargo clippy` end without a new warning. |
| Every test passes. | `cargo test --workspace` in Penelope, `cargo test` in laertes-search. No test calls a model or the network. |
| A new part has a test. | One unit test without a model call. |
| A number names its run. | Model, date and count of runs stand next to it. |
| A changed command, key or setting is in the documents. | The diff holds both files. |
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
