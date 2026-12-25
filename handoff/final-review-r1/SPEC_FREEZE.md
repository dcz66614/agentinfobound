# SPEC_FREEZE P071
Frozen spec PROJECT_BOOK/IMPLEMENTATION_PLAN 1.0.0 (2026-11-29), hashes in
README. Deviations (all disclosed, decided pre-main-run): (1) no local LLM,
scope contracted per spec R5 fallback + ADR-001; (2) C* symmetric per-stage
allocation coordinate instead of global constrained optimum; (3) terminal
guess MAP for all policies, action-decoy factor dropped; (4) learned policies
are linear softmax small policies (not MLP/PPO-SB3), PPO-style clipped update
implemented directly; (5) grid reduced from spec 144 cells (pilot degeneracy:
ceiling/floor/duplicate cells dropped, listed in protocol); (6) UI/dashboard
not built (CLI + paper only); (7) cap is upper档, realized MI reported.
