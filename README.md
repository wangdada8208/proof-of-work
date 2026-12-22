# Sikai Wang — Proof of Work

Public proof page for remote junior software engineering, AI-agent/automation, and AI-evaluation work.

**Contact:** wangdada8208@outlook.com  
**GitHub:** https://github.com/wangdada8208  
**Location:** Kaifeng, Henan, China  
**Education:** B.Eng. in Network Engineering, Henan University, Sep 2024–Jun 2028 (in progress)  
**Availability:** 20+ hours/week for remote part-time, contract, project-based, or paid-trial work

> Everything below links to original repositories or live systems. No forked repositories are presented as my own work. Numbers are only included where they can be checked.

## Best proof in 60 seconds

| Evidence | Why it matters |
|---|---|
| **Dreamshift PR #5851 (`MERGED`)** — https://github.com/dreamshiftdev/dreamshift/pull/5851 | External open-source bug fix **approved and merged into `master`** on 2026-12-21 (closes #5745). Updated MCP connector catalog classification (`kit/lib/manifest.mjs`) to classify by title, server name, and verified `publisher.domain` before description, adding support-desk/incident keywords and 7 regression assertions (30/30 kit tests + 17/17 server catalog tests passing). |
| **Linedesk PR #297** — https://github.com/linedesk/linedesk/pull/297 | External open-source bug fix + perf review turnaround (`OPEN` / `MERGEABLE`, 5/5 active CI checks green on `25fb12f`). Replaced quadratic regex HTML-comment stripping with a linear `indexOf` scan (**1.138 ms** median on `'<!--'.repeat(50_000)` vs ~3s before), added regression test, 33/33 mail tests passing. |
| **Sample benchmark task (`csv-order-reconcile`)** — [examples/terminal-bench-csv-dedup](examples/terminal-bench-csv-dedup/README.md) | Self-contained, Python stdlib-only task design sample with realistic CSV edge cases (BOM, quoted commas, float drift, duplicates, orphan/over-refunds), buggy starter script, reference solution, and automated verifier (`verify.py`). |
| **FinHot live production demo** — https://finhot.wangdada8208.xyz/en | A running finance-intelligence web product that I customized, deployed, and operate. It includes multi-source ingestion, finance taxonomy, event clustering, scoring, bilingual content, and agent-facing access. |
| **finhot-mcp** — https://github.com/wangdada8208/finhot-mcp | Original public MCP server and REST/API distribution layer for FinHot. Accepted into three upstream/public registries through merged pull requests listed below. |
| **codex-cua-jev** — https://github.com/wangdada8208/codex-cua-jev | Original public JavaScript agent-runtime bridge with **23 GitHub stars as of 2026-12-20**. It connects the native macOS Computer Use runtime to AI agents without login, guided by a TypeSafe Jev model. |
| **multi-agent-project-room** — https://github.com/wangdada8208/multi-agent-project-room | Original public multi-user, multi-agent collaborative development workspace. The backend is primarily Python; the frontend uses React/Vite/TypeScript. |
| **ByteDance and Xiaohongshu/RED AI evaluation work** | Project-based AI data annotation, rubric grading, content-quality evaluation, and model-output review. This is industry evaluation experience, not a claimed full-time engineering job. |

## 1. AI agents and automation

### codex-cua-jev — agent-runtime bridge

Repository: https://github.com/wangdada8208/codex-cua-jev

- Original public JavaScript project.
- 23 GitHub stars as of 2026-12-22.
- Bridges Codex native macOS Computer Use runtime to AI agents without login.
- Shows practical work with agent runtimes, tool boundaries, and automation safety.

### multi-agent-project-room — collaborative agent workspace

Repository: https://github.com/wangdada8208/multi-agent-project-room

- Original public project.
- Multiplayer, multi-agent collaborative development space.
- Python backend with a React/Vite/TypeScript frontend.
- Includes agent coordination surfaces and explicit human approval boundaries.

### wangdada-agent — lightweight agent API

Repository: https://github.com/wangdada8208/wangdada-agent

- Original public JavaScript project.
- Lightweight agent API and R2-backed file service.
- Shows API design, file handling, and deployment-oriented automation work.

## 2. Junior full-stack engineering

### FinHot — live production web system

Live demo: https://finhot.wangdada8208.xyz/en  
MCP repository: https://github.com/wangdada8208/finhot-mcp

![FinHot production screenshot](finhot-screenshot.png)

FinHot is a finance hotlist and market-intelligence product customized from the open-source AIHOT engine. I deployed and operate the live service. The system uses Node.js, PostgreSQL, and Docker-oriented deployment practices, with:

- multi-source financial-news ingestion;
- finance-specific taxonomy and topic organization;
- event clustering across repeated reports;
- dual 0–100 scoring for relevance/quality;
- bilingual Chinese/English reading surfaces;
- compliance-oriented editorial constraints;
- MCP, REST, `llms.txt`, and RSS access for agents and scripts.

```mermaid
flowchart LR
    A[Finance sources] --> B[Ingestion and normalization]
    B --> C[PostgreSQL]
    C --> D[Event clustering and scoring]
    D --> E[FinHot web product]
    D --> F[REST API and RSS]
    D --> G[finhot-mcp server]
    G --> H[AI agents and MCP clients]
    E --> I[Human readers]
```

### Upstream merged pull requests for FinHot distribution

These are public merged pull requests authored by `wangdada8208`:

1. Raycast Extensions — **Add FinHot MCP server to the registry**  
   https://github.com/raycast/extensions/pull/34240
2. AI4Finance Foundation / Awesome_AI4Finance — **Add FinHot to Data Sources**  
   https://github.com/AI4Finance-Foundation/Awesome_AI4Finance/pull/84
3. awesome-china-mcp — **docs(finance-data): add FinHot MCP**  
   https://github.com/zackchewa/awesome-china-mcp/pull/27

## 3. QA, evaluation, and AI-output review

### Industry evaluation experience

- ByteDance: AI data annotation, content-quality evaluation, rubric grading, and model-output review.
- Xiaohongshu/RED: AI data annotation, content-quality evaluation, rubric grading, and model-output review.
- Worked with instruction following, factual grounding, hallucination detection, naturalness, content quality, and structured rationales.

### Evaluation-adjacent engineering proof

- FinHot production quality pipeline: source selection, taxonomy, clustering, scoring, and editorial constraints.
- `financial-report-pro`: https://github.com/wangdada8208/financial-report-pro — original Python Codex skill for investment-risk-focused financial-report analysis.
- `finhot-mcp`: public machine-readable distribution layer with agent-facing access patterns.
- [`examples/terminal-bench-csv-dedup`](examples/terminal-bench-csv-dedup/README.md): self-contained Python stdlib benchmark task with failing starter script, passing reference solution, and automated verifier (`verify.py`).

### Open-source code & review turnaround

- **dreamshiftdev/dreamshift PR #5851** (**`MERGED`** into `master` on 2026-12-21): https://github.com/dreamshiftdev/dreamshift/pull/5851 — fixed MCP connector registry misclassification (#5745) by checking title, server name, and verified `publisher.domain` (reusing `publisherOf`, excluding `io.github.*`) before falling back to description, adding 7 regression assertions; approved in maintainer review and merged via merge queue (30/30 kit tests + 17/17 `server/connectorcatalog.test.ts` passing).
- **linedesk/linedesk PR #297** (`OPEN` / `MERGEABLE` / `CLEAN`, 5/5 active CI checks green as of 2026-12-22): https://github.com/linedesk/linedesk/pull/297 — decoded HTML entities in `htmlToText` and addressed maintainer review feedback by replacing quadratic regex comment stripping with a linear `indexOf` scan (`1.138 ms` median on `'<!--'.repeat(50_000)`), adding a hostile-input performance test.

## What I can do in a small paid trial

I am especially useful for scoped, verifiable work such as:

- build or repair a Python/TypeScript API integration;
- create a small evaluation harness or test set for LLM outputs;
- turn a repetitive workflow into a documented automation;
- implement a junior full-stack issue end to end with tests and a clear pull request;
- review agent-generated code or model outputs against a strict rubric;
- create reproducible terminal/software-engineering tasks with verification scripts.

A good first milestone is small and measurable: agree the acceptance criteria, I deliver the first scoped task, then the team decides whether to continue.

## Verification notes

- GitHub account: https://github.com/wangdada8208
- FinHot live demo checked publicly accessible on 2026-12-22.
- `dreamshiftdev/dreamshift#5851` (`MERGED` at `2026-12-21T08:24:30Z`), `codex-cua-jev` star count (23), and Linedesk PR #297 CI status (5/5 active checks passing, `OPEN` / `MERGEABLE` / `CLEAN`) checked through GitHub on 2026-12-22.
- Sample benchmark task verified locally on 2026-12-20 (`verify.py starter/reconcile.py` exits 1; `verify.py solution/reconcile.py` exits 0).
- This page intentionally omits private phone number, date of birth, secrets, tokens, cookies, and private-repository details.
