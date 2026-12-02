"""[TRACK B — Dev B] Unit tests verifying custom Gaussian Naive Bayes matches scikit-learn."""

import pytest


@pytest.mark.skip(reason="Pending Track B implementation of src/nb_custom.py")
def test_custom_nb_matches_sklearn() -> None:
    """Assert predictions and predicted probabilities match sklearn.naive_bayes.GaussianNB within 1e-6."""
    raise NotImplementedError
