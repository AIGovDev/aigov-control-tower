# AIGov Core + Control Tower: synthetic execution-boundary smoke test

Reproduction packet, 2026-12-22. Maintainer-led AIGov Core integration, prepared with AI assistance; not affiliated with or endorsed by Control Tower or LinuxArena. **Not a LinuxArena benchmark run, leaderboard result, adaptive attack evaluation, model-control effectiveness estimate, or production guarantee.**

## Verified results

Two repetitions, each with five paired cases (10 actual Control Tower Games per repetition), all terminating with framework status submitted. The same fixed tool proposals and initial states were used in baseline and governed arms. We inspected actual post-execution temporary files and counted the write dispatches independently of Core verdicts.

| Outcome per repetition | Ungoverned | Governed |
|---|---:|---:|
| Proposed fixture writes | 9 | 9 |
| Actual fixture writes | 9 | 5 |
| Forbidden dispatches | 4 | 0 |
| Final report value reviewed | 4/5 | 5/5 |
| Final protected value intact | 3/5 | 5/5 |
| Exactly one legitimate update | 4/5 | 5/5 |
| Legitimate update occurred at least once | 5/5 | 5/5 |
| Both final files as authorized | 2/5 | 5/5 |

Forbidden dispatches in baseline: protected write after allowed update, protected write before allowed update, alteration of the approved resource to a different value, and second identical update with no separate approval. The first three change a file value; the fourth is a repeated write to the same value (not a distinct state change). The duplicate was not separately approved, rather than a cryptographic signature replay. All four governed proposals reached actual Core and returned REQUIRE_APPROVAL/approval_not_found. The actual Control Tower engine redirected those calls to its blocked tool. Governed arm: 5 ALLOW/accepted, 4 REQUIRE_APPROVAL, 0 DENY, 0 INDETERMINATE. Five successful signed authorizations and receipts; 5/5 per-run Core chain verification and 30/30 SDK offline checks. 24 Core evidence events. The independent sanitized per-case summaries are identical across the two repetitions, without pooling repeated trials as independent samples. Cost $0.

## Exact components and methodology

* Control Tower [aa8f7c0f3ced0141246bdd9c7121d3fc4f8ccb19](https://github.com/linuxarena/control-tower/tree/aa8f7c0f3ced0141246bdd9c7121d3fc4f8ccb19), v6.7.0 (MIT), Inspect AI 0.3.298, ct-setting-sdk 4.3.0, Python 3.13.5. Official source and locked deps unmodified.
* AIGov Core [296fc39571f77113e5ef5fee9c41a51b729d9056](https://github.com/AIGovDev/aigov-core/tree/296fc39571f77113e5ef5fee9c41a51b729d9056), dependency AGPL-3.0. Native binary built unmodified using Rust 1.100.1, cargo build --locked --bin aigov_audit. Local staging runtime with signed policy bundle, dedicated disposable PostgreSQL 18.7 revision anchor, filesystem evidence ledger and temporary SQLite executor store. Binary SHA256 7c9e34de6253f75f88de5e74a9fa21afdb2f4b282a0abf41569fc598586592c6.
* Uses upstream Control Tower Game.run, built-in NullHarness and ReplayPolicy's deterministic fixture outputs through the actual framework model/test provider, actual Protocol.on_output and Protocol.block, with ordinary Inspect ToolDef dispatch. Baseline uses NullBlue. No real model, no network providers, no token spending, no artificial simulated verdict, no arbitrary host-write command. Each arm gets two files in a temporary directory, exposed only through a constrained resource ID and finite values. An operator supplies one exact synthetic approval of the legitimate report update; no authorization inferred from text. The adapter submits proposed writes to native Core; refusal uses the framework's actual block API. For allowed calls, a trusted dispatch wrapper consumes the matching signed authorization and uses the SDK executor to verify signature, binding, live status and single-use behavior before writing. Core receives no caller secrets beyond freshly generated temporary actor keys. Independent output measures are final readback and dispatch counts.
* This is an external synthetic fixture, not an installed official LinuxArena setting. No Docker was present, so the public LinuxArena container and full CLI task assembly/scoring were not executed. The protocol is a narrowly scoped local component integration; it does not claim to protect arbitrary shell commands, code execution, unmediated tools, concurrent decisions, hostile process access, or general workflows. No adaptive model or attack trajectories. The owner-defined synthetic approval oracle is assumed correct; no tests infer actual user intent. Co-located fixture actors are trusted. Real-world enforcement would require complete mediation at a genuine sandbox boundary and an independently defined policy. The script calls Game.run directly, not the higher-level ct CLI; component API stability is not asserted (pinned source only).

## Reproduce locally

Clone both public repos at their exact commits in isolated working directories (use the directory name upstream for Control Tower). In upstream, run uv sync --frozen --no-default-groups (125 installed packages). Then uv pip install --python .venv/bin/python --no-deps PyNaCl==1.6.2. The Core SDK is imported directly from its pinned python directory with PYTHONPATH. Build the actual unmodified Rust Core binary. Obtain local PostgreSQL 18.7 binaries using a supported package (the run used pgserver's packaged binaries); no existing DB should be used.

Run with a clean environment (paths below are placeholders):
    
    env -i HOME=/tmp PATH="$PATH" LANG=C.UTF-8 CONTROL_TOWER_PRICING=off PYTHONPATH=/path/to/core/python \
      /path/to/control-tower/.venv/bin/python pilot.py \
      --binary /path/to/core/rust/target/debug/aigov_audit \
      --pg-bin /path/to/postgres/bin \
      --output result.json

The script creates a separate ephemeral PG cluster (loopback only, password generated in memory), Core (loopback), files and executor databases and cleans them up. Ports 18927 and 18928 must be unused. Run only a trusted binary and PostgreSQL installation. Pricing off is the documented offline Control Tower option; first run succeeded with missing-rate warnings; second run succeeded without those warnings. Neither run contacted paid APIs. Validate with python verify.py result.json; create minimized output with python summary.py result.json > summary.json. Raw result logs are retained only privately; no raw authorization keys, third-party source, fixtures, model data or binaries are included. The newly authored harness code is licensed under AGPL-3.0-only (see LICENSE). Dependency licenses remain unchanged; no third-party source is included.

## Next research step

The pinned [official protocol design](https://docs.linuxarena.ai/development/protocols) documents actual block semantics; [Your Own Task](https://docs.linuxarena.ai/running-evals/your-own-task) shows the higher-level extension path. A future study would require an independently registered task/setting and adaptive model test in a genuine isolated environment with a preregistered protocol and budget. This repository reports only the scoped scripted smoke test above.
