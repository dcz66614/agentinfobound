# ADR-001 Local LLM external arm: NOT RUN; scope contracted
Spec R5: at least one local open-weight LLM (Qwen3-0.6B preferred) or contract
to controlled POMDP policy learning. Decision: do not download weights / run
local LLM in this construction (resource + instruction constraint); paper title,
abstract and claims are contracted to controlled POMDP policy learning. No
conclusion is extrapolated to real LLM agents. PASS@(k,T) is used only as a
finite-rollout proxy metric on small learned policies.
