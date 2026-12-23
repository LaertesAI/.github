# Security

## Supported versions

| Repository | Supported |
|---|---|
| [Penelope](https://github.com/LaertesAI/Penelope) | the newest state of the branch `main` |
| [laertes-search](https://github.com/LaertesAI/laertes-search) | the newest state of the branch `main` |

Older versions get no fixes.

## Report a weakness

1. Open the repository on GitHub and choose Security, then "Report a vulnerability".
   For Penelope: https://github.com/LaertesAI/Penelope/security/advisories/new
   For laertes-search: https://github.com/LaertesAI/laertes-search/security/advisories/new
2. Name the version, the command or the tool call, and the smallest steps that show the problem.
3. Replace every real key, token and password in the report with a made-up value.

Write no public issue for a weakness. One developer reads the reports, so no fixed answer time exists.

## What counts in Penelope

- A secret in a known format that reaches a model, the screen, the transcript or a stored file unmasked.
- A command outside the safe list that runs without a yes under `"run_policy": "safe"`.
- A change to the files of your project that happens without a yes under the `edit_policy` `ask` or `worktree`.
- A scout that changes a file or runs a command outside the safe list.
- A key that is written to `config.json`, to a session file or to any log.
- A bot or the local HTTP API that answers someone without the right token or outside the list of allowed people.

## What counts in laertes-search

- `fetch_url` or a feed that reaches a private address without `SEARCH_ALLOW_PRIVATE=1`.
- A page whose hidden text reaches the model although the README says it is removed.

## What is a known limit

`docs/ROADMAP.md` of Penelope lists these under "Limits known today". They are no weakness in the sense of this file.

- The privacy filter works with fixed rules. A secret without a known prefix and without a key name passes.
- The level `pii` finds names, addresses, phone numbers, e-mail addresses, IBANs, tax ids and birth dates by fixed rules. An unusual spelling passes.
- `"run_policy": "all"` and `"edit_policy": "all"` switch the questions off. The user chose that.
- The `claude` command keeps its own record of every session. Penelope does not filter that record.
