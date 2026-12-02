"""[TRACK B — Dev B] D4b: Leak-Free Classification Pipeline ('Liked >= 4 stars' vs 'Not Liked').

CRITICAL RULE (8.4 — Zero Data Leakage):
- Split raw merged data from `src/data_loader.py` into train/test FIRST.
- Fit all scalers, encoders, and user/movie target statistics ONLY on X_train.
- Use Stratified k-fold CV on train for model selection.

TODO (Dev B):
1. Compare DummyClassifier, CustomGaussianNB, LogisticRegression, and RandomForest/LightGBM.
2. Export metrics -> outputs/tables/model_comparison.csv.
3. Generate Confusion Matrix, ROC/PR curves, Feature Importance plots -> outputs/figures/fig_ch5_*.png.
4. Perform Error Analysis on False Positives / False Negatives.
"""
