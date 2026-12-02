"""[TRACK B — Dev B] D6: Single-Screen Interactive Streamlit Dashboard for PT10.

Run:
    streamlit run app/dashboard.py

TODO (Dev B):
- Display 4 top-level KPI cards (Total Ratings, Users, Movies, Like Rate / ROC-AUC).
- Interactive controls: Movie selector -> Top-N association rule recommendations,
  min_sup / min_lift sliders, and audience cluster filter.
- Read precomputed artifacts from `outputs/` for fast, reliable 5-minute live demo.
"""

import streamlit as st

st.set_page_config(
    page_title="MovieLens 1M — Phân Tích & Gợi Ý Phim (PT10)",
    layout="wide",
)

st.title("MovieLens 1M — Phân Tích Hành Vi Xem Phim & Gợi Ý Luật Kết Hợp (PT10)")
st.info("Dashboard khung Phase 0 đã sẵn sàng. Track B sẽ kết nối dữ liệu từ thư mục `outputs/`.")
