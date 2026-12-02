"""Shared configuration, paths, constants, and visualization palette (Phase 0).

Frozen after Phase 0. Coordinate between Track A and Track B before modifying.
"""

from pathlib import Path

# Reproducibility
RANDOM_STATE: int = 42
LIKE_THRESHOLD: int = 4  # Rating >= 4 is considered "Liked"

# Project directories
ROOT_DIR: Path = Path(__file__).resolve().parent.parent
DATA_RAW_DIR: Path = ROOT_DIR / "data" / "raw" / "ml-1m"
DATA_PROCESSED_DIR: Path = ROOT_DIR / "data" / "processed"
OUTPUTS_DIR: Path = ROOT_DIR / "outputs"
FIGURES_DIR: Path = OUTPUTS_DIR / "figures"
TABLES_DIR: Path = OUTPUTS_DIR / "tables"
RULES_DIR: Path = OUTPUTS_DIR / "rules"

# Data Contract file paths
ASSOCIATION_RULES_PATH: Path = RULES_DIR / "association_rules.parquet"
MODEL_COMPARISON_PATH: Path = TABLES_DIR / "model_comparison.csv"
CLUSTER_PROFILES_PATH: Path = TABLES_DIR / "cluster_profiles.csv"
GRAPH_CENTRAL_MOVIES_PATH: Path = TABLES_DIR / "graph_central_movies.csv"
DATA_HEALTH_BEFORE_PATH: Path = TABLES_DIR / "data_health_before.csv"
DATA_HEALTH_AFTER_PATH: Path = TABLES_DIR / "data_health_after.csv"

# Unified visualization palette (colorblind-friendly, consistent across all figures)
FIGURE_DPI: int = 300
PALETTE: dict[str, str] = {
    "primary": "#1F4E79",
    "secondary": "#2E86AB",
    "accent": "#E07A5F",
    "highlight": "#F2CC8F",
    "success": "#3D9970",
    "muted": "#8D99AE",
    "danger": "#C0392B",
}
CATEGORICAL_COLORS: list[str] = [
    "#1F4E79",
    "#E07A5F",
    "#3D9970",
    "#F2CC8F",
    "#6C5CE7",
    "#00B894",
]

# MovieLens 1M official metadata mappings
AGE_MAP: dict[int, str] = {
    1: "Under 18",
    18: "18-24",
    25: "25-34",
    35: "35-44",
    45: "45-49",
    50: "50-55",
    56: "56+",
}

OCCUPATION_MAP: dict[int, str] = {
    0: "Other / not specified",
    1: "Academic / educator",
    2: "Artist",
    3: "Clerical / admin",
    4: "College / grad student",
    5: "Customer service",
    6: "Doctor / health care",
    7: "Executive / managerial",
    8: "Farmer",
    9: "Homemaker",
    10: "K-12 student",
    11: "Lawyer",
    12: "Programmer",
    13: "Retired",
    14: "Sales / marketing",
    15: "Scientist",
    16: "Self-employed",
    17: "Technician / engineer",
    18: "Tradesman / craftsman",
    19: "Unemployed",
    20: "Writer",
}
