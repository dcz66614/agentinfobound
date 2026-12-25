> **⚠️ HONEST FAIL ARCHIVE — final review R1 `FINAL_VERDICT: FAIL` (2026-12-24 10:22 GMT, Gemini Neon High, https://gemini.google.com/app/0a788502352d3234).**
> The reviewer rejected this project: its novelty is covered by uncited
> literature (ASHT, Naghshvar & Javidi 2013; Noisy 20 Questions; AFA-POMDP;
> NoisyTV); the blind linear-policy comparison is distorted; the
> `greedy_task` baseline collapses across multiple stages; deleting the
> B=4 grid cells introduces bias; the Holm correction formula is wrong;
> the reported endpoint drifted from the preregistered endpoint; and the
> paper PDF typesetting is corrupted. This is archived honestly as a
> negative result: the title is not changed, SPEC 1.0.0 is not iterated,
> and the defects listed in `review/FINAL_VERDICT_R1.md` are recorded, not
> fixed. **Not pushed to GitHub; public release awaits Sam's approval.**
> The original README text below is retained unchanged for the record.

# P071 AgentInfoBound (知界)
Controlled POMDP policy-learning study at fixed interaction depth. Contracted
scope: no LLM arm, no LLM-agent extrapolation (research/ADR-001-llm-arm.md).
Spec: PROJECT_BOOK.md / IMPLEMENTATION_PLAN.md 1.0.0 (SHA-256 634287c9… /
0beb18c0…, MD5 matches Drive copies verified 2026-12-24).
Reproduce: `python3 scripts/run_experiments.py` then
`python3 scripts/build_paper.py`, `python3 scripts/verify_all.py`,
`python3 -m pytest tests -q`. Results single source: results/summary.json;
RESULTS_SUMMARY.md generated from it. MIT License.
