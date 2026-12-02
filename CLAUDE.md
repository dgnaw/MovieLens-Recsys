# CLAUDE.md — Project Rules for `movielens-recsys` (PT10 — Course 004759)

> Read this file before writing any code. It defines the architecture, file ownership, data contracts, and grading rules so Track A (Dev A) and Track B (Dev B) can work in parallel with AI assistance without merge conflicts or rubric violations.

---

## 1. Project Overview & Business Questions
- **Course:** Phân tích và trực quan hóa dữ liệu (`004759`), ĐH Điện Lực.
- **Topic:** `PT10` — Phân tích hành vi xem phim và gợi ý dựa trên luật kết hợp.
- **Dataset:** MovieLens 1M (GroupLens): `ratings.dat` (1,000,209 ratings), `users.dat` (6,040 users), `movies.dat` (~3,883 movies). Separator `::`, encoding `latin-1`.
- **Business Questions (D1):**
  1. Which movies are frequently liked together? *(Descriptive / Prescriptive — D4a)*
  2. What audience segments exist based on genre preferences? *(Descriptive — D4c)*
  3. Can we predict whether a user will like a movie (rating >= 4)? *(Predictive — D4b)*
- **Quantitative Success Criteria (D1):**
  - Association rules (D4a): `Lift >= 2.0`, `Kulczynski >= 0.40`, temporal `Precision@10` outperforms popularity baseline.
  - Classification (D4b): `ROC-AUC >= 0.78`, `F1 >= 0.75`, outperforming `DummyClassifier` baseline.
  - Clustering (D4c): `Silhouette Score >= 0.25` with distinct, interpretable audience personas.

---

## 2. Parallel File Ownership (Zero Merge Conflict Rule)

Each track MUST ONLY edit files it owns. Never modify the other track's files directly.

- **Shared (Frozen after Phase 0 — coordinate before editing):**
  - `CLAUDE.md`, `ROADMAP.md`, `README.md`, `requirements.txt`, `.gitignore`
  - `src/config.py`, `src/data_loader.py`, `scripts/download_data.py`
- **Track A (Dev A — D2, D3, D4a):**
  - `src/preprocessing.py`
  - `src/fpgrowth_custom.py`
  - `src/association_rules.py`
  - `notebooks/01_eda_preprocessing.ipynb` *(Member C defends)*
  - `notebooks/02_association_rules.ipynb` *(Dev A defends)*
  - `tests/test_fpgrowth_match.py`
  - `docs/STUDY_GUIDE_D2_D3.md`
  - Outputs: `outputs/rules/association_rules.parquet`, `outputs/tables/data_health_*.csv`, `outputs/figures/fig_ch2_*.png`, `outputs/figures/fig_ch3_*.png`, `outputs/figures/fig_ch4_*.png`
- **Track B (Dev B — D4b, D4c, D6 Dashboard):**
  - `src/nb_custom.py`
  - `src/classification.py`
  - `src/clustering.py`
  - `src/movie_graph.py`
  - `notebooks/03_classification.ipynb` *(Dev B defends)*
  - `notebooks/04_clustering_graph.ipynb` *(Member D defends)*
  - `app/dashboard.py`
  - `tests/test_nb_match.py`
  - `docs/STUDY_GUIDE_D4C.md`
  - Outputs: `outputs/tables/model_comparison.csv`, `outputs/tables/cluster_profiles.csv`, `outputs/tables/graph_central_movies.csv`, `outputs/figures/fig_ch5_*.png`, `outputs/figures/fig_ch6_*.png`
- **Git Workflow:**
  - Track A works on branch `feat/track-a-*`
  - Track B works on branch `feat/track-b-*`
  - Merge to `main` via PR after passing `pytest -v`.

---

## 3. Data Contracts (Interface Between Track A, Track B & Dashboard)

Both tracks communicate strictly through files in `outputs/`. Do NOT break these column names or types.

### 3.1. `outputs/rules/association_rules.parquet` (Track A → Track B `movie_graph.py` & `dashboard.py`)
Required columns:
- `antecedent_id` (`int64`) — MovieID of antecedent (1-item rule for graph/UI)
- `consequent_id` (`int64`) — MovieID of consequent (1-item rule)
- `antecedent_title` (`str`)
- `consequent_title` (`str`)
- `support` (`float64`)
- `confidence` (`float64`)
- `lift` (`float64`)
- `kulczynski` (`float64`)
- `imbalance_ratio` (`float64`)

> Track B note: While Track A is building D4a, `movie_graph.py` and `dashboard.py` can gracefully fall back to a mock/co-like edge table if `outputs/rules/association_rules.parquet` does not exist yet. Once Track A commits the file, it plugs in automatically.

### 3.2. `outputs/tables/model_comparison.csv` (Track B → Dashboard & Report)
Required columns:
- `model_name`, `precision`, `recall`, `f1`, `roc_auc`, `pr_auc`, `train_time_sec`

### 3.3. `outputs/tables/cluster_profiles.csv` (Track B → Dashboard & Report)
Required columns:
- `cluster_id`, `cluster_name`, `user_count`, `top_genres`, `avg_rating`, `dominant_age_group`

### 3.4. `outputs/tables/data_health_before.csv` & `data_health_after.csv` (Track A → Report)
Required columns:
- `table_name`, `column_name`, `dtype`, `non_null_count`, `missing_count`, `missing_pct`, `n_unique`, `notes`

---

## 4. Non-Negotiable Technical & Grading Rules

1. **Reproducibility:** ALWAYS import `RANDOM_STATE = 42` from `src/config.py`. Never hardcode other seeds.
2. **ZERO Data Leakage (D4b — Critical Penalty Rule 8.4):**
   - Split train/test FIRST on raw merged interactions from `src/data_loader.py`.
   - All scalers, encoders, user/movie mean ratings, popularity counts, and feature selectors MUST be fit ONLY on `X_train` (inside `sklearn.pipeline.Pipeline` or a train-only transformer).
   - NEVER tune hyperparameters on the test set; use Stratified k-fold CV on train.
3. **Mandatory Custom Algorithms (Rule 3.1):**
   - `src/fpgrowth_custom.py`: Pure Python FP-Growth. Must match `mlxtend.frequent_patterns.fpgrowth` 100% on frequent itemsets & support (verified by `pytest tests/test_fpgrowth_match.py`).
   - `src/nb_custom.py`: Pure NumPy Gaussian Naive Bayes. Must match `sklearn.naive_bayes.GaussianNB` predictions and probabilities within `1e-6` (verified by `pytest tests/test_nb_match.py`).
   - Keep core algorithm methods concise (`<= 30` lines per function) so they can be excerpted cleanly into the report (Rule 5.2).
4. **Honest Missing-Data Handling (D2–D3):**
   - Raw MovieLens 1M tables have 0 NaNs. Report this honestly in `data_health_before.csv`, then highlight unrated movies in `movies.dat` and >95% sparsity in the User × Movie matrix; compare >= 2 imputation strategies on the sparse matrix (e.g., 0-fill vs user-mean-centering) before `TruncatedSVD`.
5. **Visualization Standards (Rule 3.3 — Minimum 10 Programmatic Figures):**
   - Save all figures to `outputs/figures/` at **300 DPI** (`.png`).
   - Titles MUST state an insight/conclusion in Vietnamese (e.g., *"Khán giả 18–34 tuổi chấm điểm cao nhất cho Sci-Fi và Action"*, NOT *"Biểu đồ thể loại theo tuổi"*).
   - Always label x-axis, y-axis, and units. Use `PALETTE` from `src/config.py`.
   - **FORBIDDEN:** 3D charts, pie charts with > 6 slices, truncated y-axes without explicit annotation.
6. **Dashboard (`app/dashboard.py`):**
   - Single-screen Streamlit layout (`st.set_page_config(layout="wide")`).
   - 3–5 KPI cards at top + interactive filters (movie selector for recommendations, `min_sup`/`min_lift` sliders, cluster selector) reading precomputed artifacts from `outputs/` for instant demo performance.

---

## 5. Verification Commands

```bash
# 1. Download MovieLens 1M dataset
python scripts/download_data.py

# 2. Verify custom algorithms match library baselines
pytest -v

# 3. Launch Streamlit dashboard
streamlit run app/dashboard.py
```

---

## 6. Academic Integrity & AI Logging (Rule 3.5)
- Log every AI-assisted task (tool, purpose, affected module) in `docs/AI_USAGE_LOG.md` for the mandatory report appendix.
- Every code block in `fpgrowth_custom.py` and `nb_custom.py` must be reviewed and understood by the responsible developer for the oral defense (Vấn đáp C1).
