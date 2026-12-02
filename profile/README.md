<p align="center"><img src="https://raw.githubusercontent.com/LaertesAI/.github/main/profile/hero-laertes.jpg" alt="Laertes AI — Build Your AI Out of Parts" width="100%"></p>

<p align="center">
  <a href="https://github.com/LaertesAI/Panto-Engine"><img src="https://img.shields.io/badge/Panto_Engine-Apache_2.0-6FA58C?style=flat-square&labelColor=181818" alt="Panto Engine Apache 2.0"></a>
  <a href="https://github.com/LaertesAI/Penelope"><img src="https://img.shields.io/badge/Penelope-v0.12.0_(Rust)-D2693F?style=flat-square&labelColor=181818" alt="Penelope v0.12.0 Rust"></a>
  <a href="https://github.com/LaertesAI/Penelope-Desktop"><img src="https://img.shields.io/badge/Desktop-Tauri_2_(Werkbank)-262626?style=flat-square&labelColor=181818" alt="Penelope Desktop Tauri 2"></a>
</p>

# Laertes AI

**Build your AI out of parts — not one monolithic black box.**

Laertes builds modular, local-first AI infrastructure: an open-source training engine (**Panto Engine**) for small specialist models, a native Rust agent harness (**Penelope**), and a zero-Electron desktop workbench (**Penelope Desktop**).

Instead of sending every file read, JSON schema retry, and privacy redaction to a giant cloud model, we split agent work across deterministic Rust plumbing and small local specialists (0.5B–3B) trained in Day/Night sleep cycles.

## Repositories

| Repository | What it is | Status & License |
|---|---|---|
| [**Panto-Engine**](https://github.com/LaertesAI/Panto-Engine) | Day/Night sleep consolidation (`panto sleep`), LoRA distillation, vocab pruning, and transactional **Open Weight Programming** (`panto owp`) for small local models. | **Public**, `v0.1.0`, 178 tests — **Apache 2.0** *(commercial-friendly Open Source)* |
| [**Penelope**](https://github.com/LaertesAI/Penelope) | Modular terminal agent harness in Rust: `<50 µs` deterministic tool-call repair (Typestate-Eurykleia), key-scoped MVCC for parallel workers (Mitos v2), 35 providers, 83 MCP tools, local privacy filter. | **Public**, `v0.12.0` alpha, 1,340+ tests — **Source-Available** *(free personal/research download, non-commercial, no derivatives)* |
| [**Penelope-Desktop**](https://github.com/LaertesAI/Penelope-Desktop) | Native *Werkbank* graphical workbench built with Rust & Tauri 2 (zero Electron) on `penelope-core`, with sandboxed child-webview preview and cross-device Synapse sync. | `v0.1.0` alpha, 129 Rust + 386 JS tests — **Source-Available** *(non-commercial, no derivatives)* |
| **ScreenCodec MCP** | An MCP server that hands a web browser to a model as structured text instead of screenshots. | Private *(in research)* |

## Measured Numbers

Every number below is tied to a reproducible run or automated test suite (state: December 2026):

| System | Measurement | Result | Notes / Caveats |
|---|---|---|---|
| **Panto Engine + Nostos 0.6B** | Internal tool-calling (`main` / `fresh_penelope5`) | **94.2–96.5%** / **91.8%** (+56.4 pts vs base `Qwen3-0.6B`) | Runs in `<2 GB` VRAM. Official BFCL v4 over-abstention is actively being addressed via `panto sleep` + SimPO margin loss. |
| **Panto Engine** | Offline unit test suite (`panto selftest`) | **178 passing** (~5 s on CPU) | Covers sleep consolidation, OWP rollback, curriculum, speculative verify, chronos. |
| **Penelope Core** | Offline Rust test suite (`cargo test --workspace`) | **1,340+ passing** (0 network calls) | Includes Mitos-MVCC, Typestate-Eurykleia, Privacy Filter, Sisyphus, ConformalGate, Budget. |
| **Penelope Desktop** | Offline Rust + JS test suite | **129 Rust + 386 JS passing** | Native Tauri 2 shell, zero Electron. |
| **ScreenCodec MCP** | Tokens per web page (`lean`) & injection defense | **224 tokens/page** (vs 1,105–2,691 for screenshots), **0/96** injections succeeded | Synthetic benchmark; real-world web precision still being hardened. |

## Specialist Model Families

Every family has one narrow job. Penelope already has a slot for each role (backed by rules or a configurable model until the dedicated specialist ships):

| Family | Role | Current State |
|---|---|---|
| **Nostos** | Tool calling & local scout | **Active** — `Nostos 0.6B` (`Qwen3-0.6B` base) in Day/Night sleep training via Panto Engine |
| **Utis** | Privacy & PII redaction | Deterministic Rust rules live (`privacy.rs`); local model planned |
| **Tiresias** | Routing & System-1/System-2 escalation | Rule & ConformalGate logic in core; local model planned |
| **Aiolos** | Context compression & tool-output summaries | Cheap-model delegation live in Penelope; local specialist planned |
| **Argos** | Judge & verification scoring | Planned |
| **Klea** | Training data filtering & deduplication | Planned |
| **Telemach** | Coding & multi-step execution | Delegated to user's chosen main model (`claude`, DeepSeek, local, etc.) |
| **Proteus** | ML engineering & MoE architecture surgery | Planned |

<details>
<summary><strong>Research Principles & Odyssey Naming</strong></summary>

### Rules for Every Number
1. Every result names its run: model, test set, script, hardware, date, and seed.
2. Frozen test sets are created before training data and never enter training.
3. Planned targets are marked as planned — never mixed into results tables.
4. Single-run, single-seed results explicitly say so.
5. Training data comes only from open-licensed models whose terms permit training on outputs; user data never enters Laertes model training.

### Names from the Odyssey
- **Laertes:** father of Odysseus.
- **Penelope:** weaves by day and unravels by night (`penelope memory unravel`).
- **Panto (*Pantognostis*):** "the one who knows all" — logs every run and error.
- **Nostos:** the journey home. **Tiresias:** the blind seer. **Utis:** "Nobody". **Aiolos:** keeper of the winds. **Argos:** the faithful hound. **Klea (*Eurykleia*):** who recognizes the scar. **Telemach:** builder of the ship. **Proteus:** the shapeshifting sea god.

</details>

## Take Part

- **Open Source contributions (Apache 2.0):** Pull requests and benchmarks are welcome on [Panto-Engine](https://github.com/LaertesAI/Panto-Engine).
- **Bug reports & feedback for Penelope:** Open an issue on [LaertesAI/Penelope](https://github.com/LaertesAI/Penelope/issues).
- **Guidelines:** See [CONTRIBUTING.md](https://github.com/LaertesAI/.github/blob/main/CONTRIBUTING.md) and [SECURITY.md](https://github.com/LaertesAI/.github/blob/main/SECURITY.md).
