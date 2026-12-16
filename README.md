# Fika Research Lab — Project 001
## Beyond the Fresh Shot
**Started:** 17 December 2026 | **R&D cut-off:** 3 January 2027 (NZ time)

Is espresso batching a viable production model for NZ cafés, or does it simply transfer cost and labour from the rush to another part of the day?

This is a portable research pilot for OpenCode on a Mac, not a live automated service or a claim that Caye wins. No credentials, client data or paid API calls are included. The evidence register is seeded from a targeted public-source scan, not a systematic review.

### Start on your Mac
Extract the ZIP to a new folder, separate from your current website and work projects. In Terminal:
```sh
cd ~/Downloads/Espresso-Research-001
git init
git add .
git commit -m "Baseline: espresso batching research pilot"
python3 -m unittest discover -s tools -p 'test_*.py'
python3 tools/economics.py field/example_workflows.csv
opencode
```
Adjust the folder path if you extracted elsewhere. Git may ask you to configure your local author identity. Python 3 and Git are required for the optional local calculation/test; no packages needed.

Before any paid run: confirm in OpenCode/Console that the active credential is **your expiring personal Vee's OpenCode Go**, disable Use balance/fallback to extra credit if applicable, inspect the meters, and verify your allowed use. Select the exact model from /models. Do not copy keys into this project or use confidential work/customer data without permission. Compare the local/global AGENTS.md guidance; this pilot must not override security rules. See https://opencode.ai/docs/instructions and https://opencode.ai/docs/models.

Paste into OpenCode:
> Read AGENTS.md, program.md, evaluation.md, and evidence/register.csv. Run Pilot Cycle 001 only. First confirm your available web tools, selected model and that the personal account and remaining allowance have been checked by me. If you cannot verify sources, stop at a search plan. Research the Australian and New Zealand adoption signals; challenge the existing claims and record new independently sourced leads, including failed searches. Write a candidate brief and cycle log. Do not modify the fixed evaluation or original evidence snapshot. Stop for my review.

For each following cycle, explicitly approve one additional round. No unattended or infinite loops in this version. Suggested first three rounds: (1) adoption mapping and negative searches, (2) sensory quality, temperature and chemistry, (3) full-shift economics and field-test readiness. Use low-cost/free models only after verifying current prices, and reserve paid models for synthesis or external criticism. Record the active credential label, model, meter change, time and tokens if available; unknown costs are unknown, not zero.

### Contents
- `program.md` — research objective, work packages, outputs.
- `AGENTS.md` — research and security rules.
- `evaluation.md` — fixed scoring and disqualifiers.
- `evidence/register.csv` — starting source ledger, including limitations.
- `field/protocol.md` — interviews, blind tasting and 100-order service trial.
- `field/*.csv` — blank, editable field logs plus labelled synthetic scenario.
- `tools/economics.py` — transparent local comparison, with tests.
- `experiments/log.csv` — append-only cycle log.
- `backlog.md` — additional espresso projects.
- `outputs/initial-brief.md` — initial findings and future Caye NZ editorial hook.

Nothing has been published or tested on a machine. Smart Y batch mode, intended NZ configuration and arrival date require user/manufacturer confirmation before external use. On 3 January archive reviewed findings and re-test with the work-funded credential after permission. Keep 4 January free for closure.
