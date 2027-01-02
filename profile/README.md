<p align="center"><img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/weave.png" alt="Penelope sits at her loom. The cloth that leaves it is the history of the repository Penelope: one thread per file, one bright knot per change." width="100%"></p>

<p align="center"><sub>Penelope weaves a cloth for Laertes. This one is her own history. A thread is one of the 214 Rust files of 22 December, a bright knot is a commit that changed it: 532 commits from 23 November to 22 December 2026. <a href="https://github.com/LaertesAI/.github/blob/main/profile/weave.py">weave.py</a> draws it from the public repository.</sub></p>

<p align="center">
  <a href="https://huggingface.co/LaertesAI"><img src="https://img.shields.io/badge/Hugging_Face-LaertesAI_(Apache_2.0)-2B74B1?style=flat-square&labelColor=181818" alt="Hugging Face LaertesAI"></a>
  <a href="https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo"><img src="https://img.shields.io/badge/HF_Space-Live_Browser_Arena_(WASM)-17857B?style=flat-square&labelColor=181818" alt="Interactive Showcase"></a>
  <a href="https://github.com/LaertesAI/Penelope"><img src="https://img.shields.io/badge/Penelope-v0.13.5_(Rust)-D2693F?style=flat-square&labelColor=181818" alt="Penelope v0.13.5"></a>
  <a href="https://github.com/LaertesAI/laertes-search"><img src="https://img.shields.io/badge/laertes--search-MCP_(MIT)-525252?style=flat-square&labelColor=181818" alt="laertes-search MCP"></a>
  <a href="https://discord.gg/Z8H6BMJxjT"><img src="https://img.shields.io/badge/Discord-Community-5865F2?style=flat-square&logo=discord&logoColor=white&labelColor=181818" alt="Laertes AI Discord"></a>
</p>

# Laertes

Laertes builds a harness for AI agents, and small models for the jobs inside it. A harness is the program between you and a language model: it runs the tools, asks before something changes, keeps the memory and writes the bill.

## Public today

**[Penelope](https://github.com/LaertesAI/Penelope)** is that harness for the terminal, written in Rust. It works with your `claude` login, with the API key of a provider, or with a model on your own computer (Ollama, LM Studio, llama.cpp, vLLM). Rules and a cheaper model shorten long outputs, and a filter masks secrets in known formats before a model sees them. You can read and build version 0.13.5 today. The program needs a Laertes account and stays locked until its first release. It is free for personal use, teaching and non-commercial research.

**[laertes-search](https://github.com/LaertesAI/laertes-search)** is an MCP server in Rust. Your agent asks arXiv, OpenAlex, Semantic Scholar, GitHub, crates.io, PyPI, Wikipedia and more with one call and gets ranked excerpts with their addresses. It needs no login, no API key and no model. MIT licence.
```sh
cargo install --git https://github.com/LaertesAI/laertes-search
claude mcp add search -- laertes-search
```

**Six more open-source building blocks for local coding agents:**

| Repo | What it does |
|---|---|
| [laertes-budget-mcp](https://github.com/LaertesAI/laertes-budget-mcp) | Rust MCP server + CLI: compresses long build/test/diff output to a hard byte budget, keeps error blocks, raw logs stay page-able (MIT). |
| [laertes-ast-map](https://github.com/LaertesAI/laertes-ast-map) | Rust MCP server + CLI: compact repo and symbol maps (Rust, Python, TypeScript/JavaScript, Go) within a hard byte budget. Zero dependencies (MIT). |
| [laertes-redact-mcp](https://github.com/LaertesAI/laertes-redact-mcp) | Rust MCP server + CLI: 100% offline deterministic secret and PII redaction with a reversible session vault (MIT). |
| [nostos-router-sdk](https://github.com/LaertesAI/nostos-router-sdk) | Python + TypeScript SDK: Nostos routes and validates tool calls locally, with abstention and safe cloud fallback (MIT). |
| [local-coding-agent-configs](https://github.com/LaertesAI/local-coding-agent-configs) | Ready configs for Continue, Cline, Roo Code, aider, Claude Desktop, Cursor and Penelope with local models + MCP servers (MIT). |
| [tool-calling-abstention-bench](https://github.com/LaertesAI/tool-calling-abstention-bench) | Bilingual (EN/DE) LLM benchmark for unseen strict tool calling, capability-gap abstention, and prompt-injection resistance. Zero dependencies (Apache 2.0). |

**[Open Local Agent Trio on Hugging Face](https://huggingface.co/LaertesAI)** — our first three specialist models (**Nostos 0.6B**, **Telemach 1.5B**, **Telemach 7B**) are published under **Apache 2.0** as full BF16 weights and ready-to-run GGUF quantizations, alongside an open 20-case tool-calling [eval sample](https://huggingface.co/datasets/LaertesAI/nostos-tool-calling-eval-sample) and an interactive [Live Browser WASM Arena & IDE Config Builder](https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo).

## Open models on Hugging Face (Apache 2.0)

<p align="center">
  <a href="https://huggingface.co/collections/LaertesAI/ready-to-run-locally-gguf-ollama-and-lm-studio-6b2a98160ef3b914a517b4ad">
    <img src="https://huggingface.co/spaces/LaertesAI/README/resolve/main/assets/laertes-agent-trio.png" alt="The Laertes Open Local Agent Trio: Nostos 0.6B, Telemach 1.5B and Telemach 7B" width="100%">
  </a>
</p>

In a verified 3-module coding DAG inside Penelope (`models → storage → service`), filling **8 of 8 implementation slots locally** with Telemach 1.5B behind compiler and unit-test gates cut cloud tokens from `56,977` to **`4,890`** (**−91.4 %**, plus `2,544` local tokens, `3 of 3` tests passing).

| Model | Job | Measured result | Size (GGUF) | Run locally (`Ollama`) | Links |
| :--- | :--- | :--- | :---: | :--- | :---: |
| [**Nostos 0.6B**](https://huggingface.co/LaertesAI/Nostos-0.6B) | Strict JSON tool calls & abstention | **91.8 %** unseen schemas *(+56.4 pts vs `Qwen3-0.6B`)* | ~640 MB (`Q8_0`) | `ollama run hf.co/LaertesAI/Nostos-0.6B-GGUF:Q8_0` | [GGUF](https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF) · [MLX](https://huggingface.co/LaertesAI/Nostos-0.6B-MLX-8bit) · [BF16](https://huggingface.co/LaertesAI/Nostos-0.6B) |
| [**Telemach 1.5B**](https://huggingface.co/LaertesAI/Telemach-1.5B) | Fast RLVR/GRPO code worker | **73.2 %** HE · **68.3 %** HE+ · **72.5 %** MBPP · **65.1 %** MBPP+ *(+5.3 pts)* | ~1.0 GB (`Q4_K_M`) | `ollama run hf.co/LaertesAI/Telemach-1.5B-GGUF:Q8_0` | [GGUF](https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF) · [MLX](https://huggingface.co/LaertesAI/Telemach-1.5B-MLX-4bit) · [BF16](https://huggingface.co/LaertesAI/Telemach-1.5B) |
| [**Telemach 7B**](https://huggingface.co/LaertesAI/Telemach-7B) | Single-GPU RLVR coder | **87.8 %** HE · **83.5 %** HE+ · **81.0 %** MBPP · **70.4 %** MBPP+ *(4-bit NF4)* | ~4.7 GB (`Q4_K_M`) | `ollama run hf.co/LaertesAI/Telemach-7B-GGUF:Q4_K_M` | [GGUF](https://huggingface.co/LaertesAI/Telemach-7B-GGUF) · [BF16](https://huggingface.co/LaertesAI/Telemach-7B) |

- **Collections:** [Ready to Run Locally (GGUF · Ollama & LM Studio)](https://huggingface.co/collections/LaertesAI/ready-to-run-locally-gguf-ollama-and-lm-studio-6b2a98160ef3b914a517b4ad) · [Full BF16 Weights & Reproducible Evals](https://huggingface.co/collections/LaertesAI/full-bf16-weights-and-reproducible-evals-apache-20-6b2d07972ef13292993ee113)
- **Limits:** Nostos 0.6B is strictly a tool router and still over-abstains on parts of public single-turn BFCL v4. Telemach 1.5B is built for scoped modules behind test gates, not solo multi-repo refactors. Telemach 7B EvalPlus numbers above were measured in 4-bit NF4 on a single consumer GPU; full BF16 weights and GGUFs are published, and a full BF16 `vllm` head-to-head rerun is queued.

## Measured against Claude Code

Both sides got the same tasks with hidden checks, three rounds each. Euros are computed for one round with one formula for both sides, from the tokens and the list prices.

| Tasks | Claude Code | Penelope | Difference | Raw data |
|---|---|---|---|---|
| 10 hard tasks, Sonnet on both sides | 28 of 30 solved, 0.770 € | 30 of 30 solved, 0.298 € | **−61 %** | [17 Dec 2026](https://github.com/LaertesAI/Penelope/blob/main/docs/bench/2026-12-17-claude-vs-penelope.jsonl) |
| 15 tasks from SWE-bench Lite, Sonnet on both sides | 41 of 45 solved, 1.878 € | 41 of 45 solved, 1.270 € | **−32 %** | [17 Dec 2026](https://github.com/LaertesAI/Penelope/blob/main/docs/bench/2026-12-17-swebench-lite-claude-vs-penelope.jsonl) |
| 8 small programs from nothing. In Penelope Haiku works and Sonnet checks | 23 of 24 solved, 1.631 € | 23 of 24 solved, 0.425 € | **−74 %** | [RESEARCH.md](https://github.com/LaertesAI/Penelope/blob/main/docs/RESEARCH.md) |

The sets are small, so one or two solved tasks more prove nothing. Penelope needed 18 % more time on the 10 hard tasks. The setup of the last row changed after a review and has not been measured again. [RESEARCH.md](https://github.com/LaertesAI/Penelope/blob/main/docs/RESEARCH.md) lists every run, including the ones that failed.

## Eight jobs, eight small models

Two families — **Nostos** and **Telemach** — are published on Hugging Face under Apache 2.0 (BF16 + GGUF). Penelope has a place for most of the remaining jobs already; until each small specialist is ready, fixed rules or a general model do the work.

| Model | Job, and status today | Model | Job, and status today |
|---|---|---|---|
| <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/nostos.png" alt="Nostos, tool calling" width="190"> | Tool calls & abstention. **Published (Apache 2.0):** [Nostos 0.6B](https://huggingface.co/LaertesAI/Nostos-0.6B) ([GGUF](https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF)). | <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/utis.png" alt="Utis, privacy and PII detection" width="190"> | Finding secrets and personal data. Today fixed rules. |
| <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/tiresias.png" alt="Tiresias, router and decisions" width="190"> | Choosing the model for a request. Today fixed rules. | <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/aiolos.png" alt="Aiolos, compression and summaries" width="190"> | Shortening long output. Today a cheap general model. |
| <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/argos.png" alt="Argos, judge and scoring" width="190"> | Judging an answer. Today a cheap general model. | <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/telemach.png" alt="Telemach, coding and agents" width="190"> | Writing scoped code. **Published (Apache 2.0):** [Telemach 1.5B](https://huggingface.co/LaertesAI/Telemach-1.5B) & [7B](https://huggingface.co/LaertesAI/Telemach-7B) ([GGUF](https://huggingface.co/collections/LaertesAI/ready-to-run-locally-gguf-ollama-and-lm-studio-6b2a98160ef3b914a517b4ad)). |
| <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/klea.png" alt="Klea, data filter" width="190"> | Filtering training data. Not in use yet. | <img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/lockups/proteus.png" alt="Proteus, ML engineering and MoE conversion" width="190"> | Planning training runs. Not in use yet. |

Runs and data of people who use Penelope never go into the training of these models.

## Take part

A bug or an idea goes into the [issues of Penelope](https://github.com/LaertesAI/Penelope/issues/new/choose). A pull request is welcome in [laertes-search](https://github.com/LaertesAI/laertes-search). Open weights, GGUFs and eval scripts live at [huggingface.co/LaertesAI](https://huggingface.co/LaertesAI). The licence of Penelope asks for an agreement before a change, see [CONTRIBUTING.md](https://github.com/LaertesAI/.github/blob/main/CONTRIBUTING.md). A weakness goes to a [private report](https://github.com/LaertesAI/.github/blob/main/SECURITY.md).

<sub>The names come from the Odyssey. By day Penelope weaves a shroud for Laertes, at night she undoes part of it. <code>penelope memory unravel</code> does that with the newest notes.</sub>
