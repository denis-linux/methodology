# Archive iteration 01 — TheAlgorithms/Python
16.12.2026. Uploaded Python-master.zip: 1608 Python files inventoried; 11 selected files inspected via AST/docstrings, knapsack source read in full. Not exhaustive.
## Transfers (candidates)
- graphs/a_star.py, graphs/multi_heuristic_astar.py → VWFP/ADE: search states of partial algorithms with cost and multiple heuristics; no optimality claim without admissibility.
- searches/simulated_annealing.py → ADE: probabilistic acceptance of worse intermediate candidates, retain best verified result.
- genetic_algorithm/basic_string.py → ADE: selection/crossover/mutation of typed compatible algorithm blocks; test correctness before ranking.
- graphs/page_rank.py → EAE: graph centrality as optional retrieval feature, not truth.
- other/lfu_cache.py, other/lru_cache.py → EAE: recency/frequency of verified experience, pinned evidence and ACL; eviction from working cache not archive.
- machine_learning/frequent_pattern_growth.py → SDL: mine co-occurring actions; order/causality require separate sequence tests.
- data_structures/hashing/bloom_filter.py → ADE: approximate duplicate prefilter; confirm positives with exact hash, never discard solely on Bloom.
- graphs/g_topological_sort.py → planning: order dependencies in DAG; detect cycles separately.
- dynamic_programming/knapsack.py → EAE: select evidence by estimated utility and token cost under fixed budget; mandatory evidence reserved first; additive utility assumption, dependencies/redundancy require extension.
## Executed synthetic test
Independent implementation of 0/1 DP (not execution of archive code). Python random.Random(42), 500 cases, 12 items each, integer cost uniform 1..20, utility 1..100, budget 40. Compare greedy utility/cost with exact DP; exhaustive enumeration of 4096 subsets confirms every DP result. DP wins 216/500, ties 284, loses 0; mean per-case relative utility gain 1.979%, max 18.103%. This proves only synthetic additive objective improvement, not LLM answer quality. DP O(nB) time, O(B) memory for value only; reconstruct selection separately. No latency benchmark.
## Next
Measure real retrieval utility on held-out questions, compare top-k, ratio greedy, DP and diversity-aware selection. Include tokenizer overhead, source dependencies and total retrieval latency. ADE should select candidate mechanism by input/output/constraints, not name similarity. Record source, adaptation, baseline, test and status. No runtime changes.
