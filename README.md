<p align="center">
  <img src="assets/brand/banner.png" alt="muhib-karim: AI engineering, verification and validation, and developer tools." width="100%">
</p>

<p align="center">
  <img src="assets/brand/logo.svg" alt="muhib-karim emblem" width="60" height="60">
</p>

<p align="center">
  <a href="#flagship-products"><img src="assets/brand/btn-flagship.svg" alt="Flagship Products"></a>
  <a href="#verification--eval-systems"><img src="assets/brand/btn-devtools.svg" alt="Verification &amp; Eval"></a>
  <a href="#developer-tools--utilities"><img src="assets/brand/btn-apps.svg" alt="Developer Tools"></a>
  <a href="#how-i-work"><img src="assets/brand/btn-standards.svg" alt="How I Work"></a>
</p>

<p align="center">
  <a href="https://github.com/muhib-karim/muhib-karim/stargazers"><img src="https://img.shields.io/github/stars/muhib-karim/muhib-karim?style=for-the-badge&color=FBBF24&label=Stars" alt="GitHub Stars"></a>
  <a href="https://github.com/muhib-karim/muhib-karim/network/members"><img src="https://img.shields.io/github/forks/muhib-karim/muhib-karim?style=for-the-badge&color=38BDF8&label=Forks" alt="GitHub Forks"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/muhib-karim/muhib-karim?style=for-the-badge&color=A78BFA&label=License" alt="License: MIT"></a>
  <a href="https://buymeacoffee.com/muhib.karim"><img src="https://img.shields.io/badge/Buy%20Me%20a%20Coffee-Support-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=071222&labelColor=0B192E" alt="Buy Me a Coffee"></a>
</p>

# muhib-karim

I work on AI engineering and software verification and validation (V&V). I came to software through automotive test engineering, so I build tools the way I was trained to test: written requirements, repeatable checks, and raw evidence someone else can inspect.

Portfolio & interactive catalog: **[muhibkarim.me](https://muhibkarim.me)** · Open to AI engineering and V&V roles in Australia.

<p align="center">
  <img src="assets/brand/poster.png" alt="Core engineering domains and shipped systems" width="100%">
</p>

## Verified Traction

<p align="center">
  <img src="./docs/portfolio-stats.svg" alt="Live public portfolio scorecard for muhib-karim" width="100%">
</p>

| Project / Platform | Verified Scale | Live Link |
| --- | --- | --- |
| **Rambler-Bangla** | **13,000+** release downloads | [GitHub Releases](https://github.com/muhib-karim/Rambler-Bangla/releases) |
| **Open VSX Extensions** (`Claude-Proxy-Extension` & `antigravity-workflow-kit`) | **12,000+** combined downloads | [Claude-Proxy-Extension](https://open-vsx.org/extension/ai-dev-2024/claude-proxy-status) · [antigravity-workflow-kit](https://open-vsx.org/extension/ai-dev-2024/antigravity-workflow-kit) |
| **Humming Keyboard** | **580+** release downloads | [GitHub Releases](https://github.com/muhib-karim/humming-keyboard/releases) |

## Flagship Products

- **[humming-keyboard](https://github.com/muhib-karim/humming-keyboard)** (`v2.1.0`): **active 5-platform flagship** for private offline voice dictation, developer vocabulary & compound fusion (`vocab.rs`), anti-aliased sinc DSP & idle RAM unload, Command Mode, botless Meeting Notepad, Whisper Mode, and built-in loopback MCP server across Android (FlorisBoard + Parakeet + Bangla phonetic), iOS, Windows, macOS, and Linux, powered by `rust/humming-core`. [Site](https://muhib-karim.github.io/humming-keyboard/) [![CI](https://github.com/muhib-karim/humming-keyboard/actions/workflows/quality.yml/badge.svg)](https://github.com/muhib-karim/humming-keyboard/actions/workflows/quality.yml)
- **[shobdo](https://github.com/muhib-karim/shobdo)**: tiny open-source Bangla speech (18 MB) and Banglish/code-mix/dialect neural models (40 MB) running 100% locally in the browser via ONNX Runtime Web. Apache-2.0. [Site](https://muhib-karim.github.io/shobdo/) [![CI](https://github.com/muhib-karim/shobdo/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/shobdo/actions/workflows/ci.yml)
- **[Rambler-Bangla](https://github.com/muhib-karim/Rambler-Bangla)**: Bengali-first voice typing and Morphe patch suite for Gboard 18.5.4 with **13,000+** release downloads, fail-closed fingerprint guards, and device-free CI verification. Source only, no APKs. [Site](https://muhib-karim.github.io/Rambler-Bangla/) [![CI](https://github.com/muhib-karim/Rambler-Bangla/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/Rambler-Bangla/actions/workflows/ci.yml)
- **[sitara](https://github.com/muhib-karim/sitara)**: multi-platform Liquid Glass music studio for Android, Desktop & Web PWA powered by Rust SIMD128/WASM, AutoEQ, SponsorBlock, and word-by-word lyrics (`25` releases). [Site](https://muhib-karim.github.io/sitara/) [![CI](https://github.com/muhib-karim/sitara/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/sitara/actions/workflows/ci.yml)
- **[google-photos-toolbox](https://github.com/muhib-karim/google-photos-toolbox)**: zero-dependency, 100% client-side Google Photos v2.0 Pro organizer, IndexedDB delta indexer, Immich/PhotoPrism migration bridge, Takeout cloud reconciler, non-lossy duplicate merger, and quota forecaster across Desktop & Mobile browsers (CWS MV3, Firefox XPI, Userscript, Bookmarklet), accelerated with `rust/gptb-wasm` (80.9 KB `.wasm`: 11.5x quota forecast, 7.09x album union, 3.79x dHash MIH) and verified across both Pure-TS and WASM suites. [Site](https://muhib-karim.github.io/google-photos-toolbox/) [![CI](https://github.com/muhib-karim/google-photos-toolbox/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/google-photos-toolbox/actions/workflows/ci.yml)
- **[universal-android-flasher](https://github.com/muhib-karim/universal-android-flasher)** (`v2.2.2`): open-source phone-to-phone Android USB OTG and browser WebUSB OS installer (Odin/LOKE, Sparse Fastboot, ADB Sideload, 638+ phones, 56 OEMs, 15 OS ecosystems) accelerated with `rust/flasher-fast` (C-ABI + 81.8 KB `.wasm`: 62.0x native / 12.96x WASM LZ4 decompression, 28.0x native / 4.50x WASM SHA-256). [Site](https://muhib-karim.github.io/universal-android-flasher/) [![CI](https://github.com/muhib-karim/universal-android-flasher/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/universal-android-flasher/actions/workflows/ci.yml)
- **[code-video-kit](https://github.com/muhib-karim/code-video-kit)**: 34 typed Remotion components for code and data videos, with a rendered gallery and measured render times; accelerated with `rust/cvk-wasm` (WebAssembly: 10.4x line-range parsing, 7.32x bar-race, 5.13x tokenization, 5.11x QR encoding) and pure-TS fallback. [Site](https://muhib-karim.github.io/code-video-kit/) [![CI](https://github.com/muhib-karim/code-video-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/code-video-kit/actions/workflows/ci.yml)
- **[HoliBooks](https://github.com/muhib-karim/HoliBooks)** (`v2.1.0`): modernized Light/Sepia/Dark archival PWA scripture reader for the Quran, Bible, Bhagavad Gita, Torah, Guru Granth Sahib, and Dhammapada with bookmarks, search, and audio, powered by `rust/holibooks-search` (83.5 KB `.wasm`: 794.7x multi-script BM25 search across 50k verses vs linear scan, 2.07x diacritic folding). [Site](https://holibooks.vercel.app) [![CI](https://github.com/muhib-karim/HoliBooks/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/HoliBooks/actions/workflows/ci.yml)
- **[Antigravity-Claude-Code-Proxy](https://github.com/muhib-karim/Antigravity-Claude-Code-Proxy)**: local Anthropic API gateway so Claude Code can route to Gemini, Claude (via Google Cloud Code), and Perplexity, accelerated with `rust/proxy-fast` (N-API v3: 2.71x token counting, 2.60x secret redaction, 2.45x SSE translation) and pure-JS fallback; extends [antigravity-claude-proxy](https://github.com/badrisnarayanan/antigravity-claude-proxy). [Site](https://muhib-karim.github.io/Antigravity-Claude-Code-Proxy/) [![CI](https://github.com/muhib-karim/Antigravity-Claude-Code-Proxy/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/Antigravity-Claude-Code-Proxy/actions/workflows/ci.yml)
- **[openclaw-desktop](https://github.com/muhib-karim/openclaw-desktop)**: Tauri 2 + Rust + React desktop supervisor for OpenClaw: installs the CLI, monitors the local gateway, embeds its token-authenticated dashboard, streams logs, and runs diagnostics (fat-LTO native optimization: 80.6x in-process PATH lookup, 40.7x log ring buffer, 4.75x reverse log tail). [Site](https://muhib-karim.github.io/openclaw-desktop/) [![CI](https://github.com/muhib-karim/openclaw-desktop/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/openclaw-desktop/actions/workflows/ci.yml)
- **[codex-manager](https://github.com/muhib-karim/codex-manager)**: Tauri v2 desktop app for managing multiple OpenAI API accounts with encrypted local storage, usage tracking, and a 4-strategy local proxy (fat-LTO native optimization: 12.4x lock-free RoundRobin, 3.19x header filter, 2.21x streaming JSON hints, WAL SQLite + key zeroization). [Site](https://muhib-karim.github.io/codex-manager/) [![CI](https://github.com/muhib-karim/codex-manager/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/codex-manager/actions/workflows/ci.yml)

## Verification & Eval Systems

- **[agent-eval-harness](https://github.com/muhib-karim/agent-eval-harness)**: compares coding models and agent CLIs on identical tasks with hidden pytest grading, unbiased pass@k, and JSONL evidence with SHA-256 provenance; accelerated with `rust/eval_fast` (PyO3/Rayon: 48.2x batch pass@k, 45.2x bootstrap CI, 13.0x Myers diff, 9.4x JSONL summary) and pure-Python fallback. [Site](https://muhib-karim.github.io/agent-eval-harness/) [![CI](https://github.com/muhib-karim/agent-eval-harness/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/agent-eval-harness/actions/workflows/ci.yml)
- **[api-vv-toolkit](https://github.com/muhib-karim/api-vv-toolkit)**: generates API tests from an OpenAPI 3.x spec and written requirements, runs them with httpx, and reports a requirements traceability matrix with a CI exit-code gate; accelerated with `rust/vv_fast` (PyO3/Rayon: 80.3x JSON-Schema 2020-12 validation, 61.9x case tracing, 12.9x traceability matrix). [Site](https://muhib-karim.github.io/api-vv-toolkit/) [![CI](https://github.com/muhib-karim/api-vv-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/api-vv-toolkit/actions/workflows/ci.yml)
- **[codegraph](https://github.com/muhib-karim/codegraph)**: indexes Python, Java, TypeScript, and JavaScript into an embedded code graph and answers callers, inheritance, dead-code, and change-impact queries with file:line evidence; accelerated with `rust/codegraph_fast` (PyO3/Rayon CSR: 698x blast-radius impact, 42.6x dead-code, 15.7x Tarjan SCC). [Site](https://muhib-karim.github.io/codegraph/) [![CI](https://github.com/muhib-karim/codegraph/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/codegraph/actions/workflows/ci.yml)
- **[bangla-llm-eval](https://github.com/muhib-karim/bangla-llm-eval)**: reproducible Bangla (Bengali) evaluation of LLMs covering translation, NLI, and Bengali numerals, with raw outputs and a live leaderboard; accelerated with `rust/bleval_fast` (PyO3/Rayon: 693x stratified bootstrap CI, 63.1x corpus chrF++ with 0.00 diff vs sacrebleu, 44.4x canonical exact match). [Site](https://muhib-karim.github.io/bangla-llm-eval/) [![CI](https://github.com/muhib-karim/bangla-llm-eval/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/bangla-llm-eval/actions/workflows/ci.yml)

## Developer Tools & Utilities

- **[Claude-Proxy-Extension](https://github.com/muhib-karim/Claude-Proxy-Extension)**: VS Code extension for a local Claude/Gemini proxy: per-window model switching, live per-account quota bars, and PM2 status-bar toggle, accelerated with `rust/claude-proxy-ext-fast` (N-API v3: 5.33x secret redaction, 4.43x process scan, 2.05x quota JSON parsing). [Open VSX](https://open-vsx.org/extension/ai-dev-2024/claude-proxy-status) [![CI](https://github.com/muhib-karim/Claude-Proxy-Extension/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/Claude-Proxy-Extension/actions/workflows/ci.yml)
- **[antigravity-workflow-kit](https://github.com/muhib-karim/antigravity-workflow-kit)**: VS Code extension for the Antigravity editor with CDP auto-accept, command deny-list, circuit breaker, and rate limiter, accelerated with `rust/workflow-kit-fast` (N-API v3: 6.92x 20-rule code review, 4.52x task classification, 2.66x command checks). [Open VSX](https://open-vsx.org/extension/ai-dev-2024/antigravity-workflow-kit) [![CI](https://github.com/muhib-karim/antigravity-workflow-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/antigravity-workflow-kit/actions/workflows/ci.yml)
- **[opencode-superapp](https://github.com/muhib-karim/opencode-superapp)**: schema-validated registry of 51 MCP servers and 7 one-command stacks for OpenCode, with a zero-dependency Node.js installer that merges configs atomically and never writes secrets, accelerated with `rust/superapp-fast` (N-API v3: 3.46x O(1) indexing, 3.35x secret scanning, 1.87x kit validation). [Site](https://muhib-karim.github.io/opencode-superapp/) [![CI](https://github.com/muhib-karim/opencode-superapp/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/opencode-superapp/actions/workflows/ci.yml)
- **[dsh-auto-resume](https://github.com/muhib-karim/dsh-auto-resume)**: host-level DeepSeek Harness plugin that automatically resumes interrupted conversations and re-arms active `/goal` tasks across Desktop, Web, CLI, and mobile in 8 languages, accelerated with `rust/resume-fast` (N-API v3: 4.96x locale scanning, 4.86x JSONL scanning, 3.30x backoff). [Site](https://muhib-karim.github.io/dsh-auto-resume/) [![CI](https://github.com/muhib-karim/dsh-auto-resume/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/dsh-auto-resume/actions/workflows/ci.yml)
- **[dsh-warden](https://github.com/muhib-karim/dsh-warden)**: self-hosted DeepSeek Harness watchdog for cross-session bus coordination, VM health, and disk hygiene, accelerated with `rust/warden-fast` (N-API v3: 527x bus open, 55.7x VM status, 4.6x bus verify/read) and pure-JS fallback.
- **[bounty-radar](https://github.com/muhib-karim/bounty-radar)**: daily sweep of live, payable open-source bounties with repo-liveness checks and spam filtering; publishes HTML/RSS/JSON, an MCP server, and a Cloudflare Worker API, accelerated with `rust/bounty-fast` (N-API v3: up to 66.2x dedupe/scoring, 14.5x HTML extraction, 3.35x XML escaping). [Site](https://muhib-karim.github.io/bounty-radar/) [![CI](https://github.com/muhib-karim/bounty-radar/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/bounty-radar/actions/workflows/ci.yml)
- **[OpenSH](https://github.com/muhib-karim/OpenSH)**: natural-language shell turning plain English into one inspected PowerShell, Bash, or Zsh command behind a confirmation guard, accelerated with `rust/opensh_fast` (PyO3 DFA: 13.6x batch guard, 10.8x per-call guard, 5.41x secret redaction). [Site](https://opensh.vercel.app) [![CI](https://github.com/muhib-karim/OpenSH/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/OpenSH/actions/workflows/ci.yml)
- **[NewTerminal-AI](https://github.com/muhib-karim/NewTerminal-AI)**: PowerShell module translating plain-English requests into PowerShell commands behind an AST-based destructive-command gate, hardened and Pester-tested on Ubuntu and Windows (519 checks in both modes) with `rust/ntai-fast` (C-ABI: 86.4x safety gate batch, 10.5x secret redaction, 4.60x history scoring). [Site](https://muhib-karim.github.io/NewTerminal-AI/) [![CI](https://github.com/muhib-karim/NewTerminal-AI/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/NewTerminal-AI/actions/workflows/ci.yml)
- **[google-takeout-metadata-fixer](https://github.com/muhib-karim/google-takeout-metadata-fixer)**: Python CLI restoring EXIF dates, GPS coordinates, descriptions, and people tags to Google Photos Takeout exports, accelerated with `rust/takeout_fast` (PyO3/Rayon/Aho-Corasick: 10.7x magic-byte scan, 8.42x EXIF date scan, 4.55x ZIP CD parse). [Site](https://muhib-karim.github.io/google-takeout-metadata-fixer/) [![CI](https://github.com/muhib-karim/google-takeout-metadata-fixer/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/google-takeout-metadata-fixer/actions/workflows/ci.yml)
- **[gptk-date-restorer](https://github.com/muhib-karim/gptk-date-restorer)**: Trusted-Types-safe Google Photos Toolkit companion userscript (v2.0.0) with strict Gregorian/sub-hour timezone validation and `rust/date-matcher-wasm` (57.6 KB `.wasm`: 154.9x 50k×50k library matching, 4.65x timestamp/E7 normalization).
- **[markdown-resume-micro](https://github.com/muhib-karim/markdown-resume-micro)**: 100% client-side Markdown resume builder with live preview, 3 print themes, browser PDF, standalone HTML export, and offline CLI, powered by `rust/mdresume-wasm` (85.4 KB `.wasm`: 49.3x ReDoS-free linear rendering, 4.72x full document render). [Site](https://muhib-karim.github.io/markdown-resume-micro/) [![CI](https://github.com/muhib-karim/markdown-resume-micro/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/markdown-resume-micro/actions/workflows/ci.yml)
- **[voip-saas-platform](https://github.com/muhib-karim/voip-saas-platform)**: full-stack VoIP SaaS reference with Express JWT auth, signed Telnyx webhooks, atomic prepaid wallet, React softphone, and Expo client, accelerated with `rust/voip-fast` (N-API v3: 4.53x E.164 LPM routing, 4.27x rate limiter, 3.90x batch CDR rating, 3.15x Stripe HMAC). [Site](https://muhib-karim.github.io/voip-saas-platform/) [![CI](https://github.com/muhib-karim/voip-saas-platform/actions/workflows/ci.yml/badge.svg)](https://github.com/muhib-karim/voip-saas-platform/actions/workflows/ci.yml)

## Archived & Maintenance

- **[sonu](https://github.com/muhib-karim/sonu)** *(Archived)*: former desktop-only [Handy](https://github.com/cjpais/Handy) fork consolidated into **[humming-keyboard](https://github.com/muhib-karim/humming-keyboard)**; archive kept read-only for reference. [Site](https://muhib-karim.github.io/sonu/)
- **[VoiceDicatationCodex](https://github.com/muhib-karim/VoiceDicatationCodex)** *(Archived)*: earlier Windows-only C#/.NET 8 WPF voice dictation prototype consolidated into **[humming-keyboard](https://github.com/muhib-karim/humming-keyboard)**; archive kept read-only for reference. [Site](https://muhib-karim.github.io/VoiceDicatationCodex/)
- **[Rambler-Bangla-Public](https://github.com/muhib-karim/Rambler-Bangla-Public)** *(Archived)*: earlier fail-closed smali patch layer for Bengali voice typing on Android; consolidated under **[Rambler-Bangla](https://github.com/muhib-karim/Rambler-Bangla)**.
- **[vehicle-selector-pro](https://github.com/muhib-karim/vehicle-selector-pro)** *(Archived / Reference)*: multi-tenant Ruby on Rails Shopify automotive fitment reference with cascading YMM/OE search and `rust/fitment-fast` (Ruby Fiddle C-ABI: 17.1x YMM hierarchy, 9.04x HMAC). [Site](https://muhib-karim.github.io/vehicle-selector-pro/)

## How I Work

- **Written requirements:** tests start from explicit specifications and report results in a traceability matrix.
- **Independent verification:** hidden pytest grading, labeled retrieval evals, and fail-closed spec validation gates.
- **Inspectable raw evidence:** JSONL with SHA-256 provenance, raw model outputs, and exact `file:line` references.
- **Automated security and CI:** every public repository runs CI, CodeQL static analysis, and Dependabot checks; every badge links directly to workflow runs.

**Core stack:** Rust (Tauri, PyO3, N-API, WebAssembly), Python (pytest, pydantic, httpx), TypeScript (React, Remotion, Vitest), JavaScript (Node.js, Express), Kotlin (Jetpack Compose), SwiftUI, C# (.NET 8, WPF), Ruby on Rails, PowerShell, tree-sitter, sherpa-onnx, ONNX Runtime Web, MCP, GitHub Actions.

## Support

<p align="center">
  If <strong>muhib-karim's open-source work</strong> saves you time, consider supporting ongoing development:
</p>
<p align="center">
  <a href="https://buymeacoffee.com/muhib.karim" target="_blank" rel="noopener noreferrer">
    <img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me a Coffee" height="48">
  </a>
</p>
