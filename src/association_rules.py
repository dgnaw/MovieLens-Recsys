"""[TRACK A — Dev A] D4a: Association Rule Mining, Lift/Kulczynski/IR Filtering & Temporal Evaluation.

TODO (Dev A):
1. Build user transaction baskets (movies rated >= LIKE_THRESHOLD from src/config.py).
2. Benchmark custom FP-Growth vs mlxtend across min_sup grid.
3. Compute Support, Confidence, Lift, Kulczynski, and Imbalance Ratio (IR).
4. Export 1-to-1 rules matching Data Contract -> outputs/rules/association_rules.parquet.
5. Temporal split evaluation (80% older ratings -> 20% newer ratings): Precision@10, HitRate@10 vs popularity baseline.
"""
