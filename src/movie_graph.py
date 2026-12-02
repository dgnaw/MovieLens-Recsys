"""[TRACK B — Dev B] D4c: Movie Similarity Graph (NetworkX Centrality & Community Detection).

TODO (Dev B):
1. Load `outputs/rules/association_rules.parquet` (or temporary co-like fallback until Track A merges).
2. Build undirected/directed NetworkX graph (nodes = movies, edge weight = lift / kulczynski).
3. Compute Degree Centrality, Betweenness Centrality, PageRank; detect communities (Louvain / Greedy Modularity).
4. Export top central & bridge movies -> outputs/tables/graph_central_movies.csv & graph figure -> outputs/figures/fig_ch6_*.png.
"""
