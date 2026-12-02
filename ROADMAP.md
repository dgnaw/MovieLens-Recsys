# ROADMAP & PHÂN CÔNG CÔNG VIỆC — `movielens-recsys` (PT10)

> **Học phần:** Phân tích và trực quan hóa dữ liệu (`004759`)  
> **Mục tiêu:** Đạt mức **Xuất sắc (9,0–10,0/10)** toàn bộ tiêu chí A1–A7, B, C1–C2.  
> **Nguyên tắc phối hợp:** 2 người code chính (**Dev A** và **Dev B**) làm **song song ~90% thời gian** không cần đợi nhau, dựa trên hợp đồng dữ liệu (Data Contract) trong `CLAUDE.md`. 2 thành viên còn lại (**Member C** và **Member D**) phụ trách báo cáo, slide, format và bảo vệ phần D2–D3 / D4c.

---

## 1. Phân Công Tổng Quan (4 Thành Viên)

### 1.1. Bảng phân công nộp giảng viên (Phụ lục B)

| TT | Thành viên | Giai đoạn phụ trách (Phụ lục B) | Mục trong báo cáo | Đóng góp |
| :---: | :--- | :--- | :--- | :---: |
| 1 | **Dev A** (Code chính 1) | D4a (Tự cài FP-Growth, luật kết hợp, đánh giá theo thời gian), kiến trúc mã nguồn | Chương 4, Phụ lục mã tự cài FP-Growth | 25% |
| 2 | **Dev B** (Code chính 2) | D4b (Tự cài Gaussian Naive Bayes, phân lớp, phân tích lỗi), Dashboard Streamlit | Chương 5, Chương 7 (Dashboard), Phụ lục mã tự cài phân lớp | 25% |
| 3 | **Member C** (Hỗ trợ 1) | D1 (Nghiệp vụ), D2–D3 (Khám phá, báo cáo sức khỏe dữ liệu, pipeline tiền xử lý & SVD) | Tóm tắt lãnh đạo, Chương 1, 2, 3 | 25% |
| 4 | **Member D** (Hỗ trợ 2) | D4c (Phân cụm khán giả & đồ thị phim NetworkX), D5–D6 (Khuyến nghị, biên tập) | Chương 6, Chương 7 (Khuyến nghị/Hạn chế), Chương 8, TLTK & Phụ lục AI | 25% |

---

## 2. Chi Tiết Nhiệm Vụ Cho Từng Dev (Làm Song Song)

### Track A — Dành cho **Dev A** (Nhánh Git: `feat/track-a-*`)

**File bạn sở hữu (chỉ sửa các file này):**
- `src/preprocessing.py`
- `src/fpgrowth_custom.py`
- `src/association_rules.py`
- `notebooks/01_eda_preprocessing.ipynb`
- `notebooks/02_association_rules.ipynb`
- `tests/test_fpgrowth_match.py`
- `docs/STUDY_GUIDE_D2_D3.md`

**Checklist công việc của Dev A:**
- [ ] **D2 — Hiểu dữ liệu (`preprocessing.py` + `01_eda_preprocessing.ipynb`):**
  - Xuất bảng `outputs/tables/data_health_before.csv` (số dòng, cột, kiểu, thang đo, missing, trùng lặp, phim chưa có đánh giá).
  - Thống kê mô tả (mean, median, std, Q1/Q2/Q3) và vẽ ≥ 3 biểu đồ phân phối (`fig_ch2_*.png`, 300 DPI, tiêu đề kết luận tiếng Việt).
  - Tổng quát hóa theo phân cấp khái niệm: Nhóm tuổi, Thập kỷ phát hành, Nhóm thể loại.
- [ ] **D3 — Chuẩn bị dữ liệu (`preprocessing.py` + `01_eda_preprocessing.ipynb`):**
  - Tích hợp 3 bảng (`ratings`, `users`, `movies`), kiểm định dư thừa/liên hệ bằng **χ²** (VD: Giới tính × Thể loại, Nhóm tuổi × Thể loại).
  - Chuẩn hóa điểm theo từng user (mean-centering / z-score theo user).
  - So sánh **≥ 2 cách xử lý thiếu trên ma trận thưa User × Movie** (điền 0 vs điền trung bình user) trước khi giảm chiều bằng **`TruncatedSVD`**, vẽ đồ thị phương sai giải thích tích lũy (`fig_ch3_*.png`).
  - Xuất `outputs/tables/data_health_after.csv`.
- [ ] **D4a — Luật kết hợp & Tự cài FP-Growth (`fpgrowth_custom.py`, `association_rules.py`, `02_association_rules.ipynb`):**
  - Xây dựng cơ sở dữ liệu giao dịch: mỗi user là 1 giao dịch gồm các phim chấm ≥ 4 sao.
  - **Tự lập trình thuật toán FP-Growth** bằng thuần Python trong `src/fpgrowth_custom.py` (mỗi hàm ngắn gọn ≤ 30 dòng để trích vào báo cáo).
  - Viết `tests/test_fpgrowth_match.py` chứng minh kết quả khớp **100%** với `mlxtend.frequent_patterns.fpgrowth`.
  - Khảo sát `min_sup` và `min_conf` có căn cứ (vẽ biểu đồ số tập phổ biến / số luật / thời gian chạy).
  - Tính **Lift**, **Kulczynski**, và **Imbalance Ratio (IR)** để loại luật giả từ phim quá phổ biến. Diễn giải **≥ 5 luật có giá trị nghiệp vụ**.
  - **Mở rộng:** Đánh giá gợi ý theo thời gian (80% đánh giá cũ theo `timestamp` → kiểm tra `Precision@10` / `HitRate@10` trên 20% đánh giá mới, so với baseline phim phổ biến).
  - **Quan trọng (Data Contract):** Xuất `outputs/rules/association_rules.parquet` đúng schema trong `CLAUDE.md` để Dev B cắm vào đồ thị phim và Dashboard!
- [ ] **Hỗ trợ bảo vệ:** Viết `docs/STUDY_GUIDE_D2_D3.md` giải thích rõ từng quyết định D2–D3 cho Member C học để trả lời vấn đáp C1.

---

### Track B — Dành cho **Dev B** (Nhánh Git: `feat/track-b-*`)

**File bạn sở hữu (chỉ sửa các file này):**
- `src/nb_custom.py`
- `src/classification.py`
- `src/clustering.py`
- `src/movie_graph.py`
- `notebooks/03_classification.ipynb`
- `notebooks/04_clustering_graph.ipynb`
- `app/dashboard.py`
- `tests/test_nb_match.py`
- `docs/STUDY_GUIDE_D4C.md`

**Checklist công việc của Dev B:**
- [ ] **D4b — Phân lớp & Tự cài Gaussian Naive Bayes (`nb_custom.py`, `classification.py`, `03_classification.ipynb`):**
  - Đọc trực tiếp dữ liệu thô từ `src/data_loader.py` (KHÔNG cần chờ Track A!).
  - Tạo nhãn mục tiêu nhị phân `is_liked = (rating >= 4).astype(int)`.
  - **CHỐNG RÒ RỈ DỮ LIỆU:** Chia Train/Test (80/20 stratified hoặc theo thời gian) **TRƯỚC** mọi bước tính `user_avg_rating`, `movie_avg_rating`, `movie_popularity`, scaling và encoding. Mọi transformer phải fit **chỉ trên `X_train`**.
  - **Tự lập trình Gaussian Naive Bayes** bằng thuần NumPy trong `src/nb_custom.py` (hàm ≤ 30 dòng).
  - Viết `tests/test_nb_match.py` chứng minh khớp `sklearn.naive_bayes.GaussianNB` (sai số < `1e-6`).
  - Huấn luyện & so sánh bằng **Stratified k-fold CV** trên tập train: `DummyClassifier` (baseline), `Custom GaussianNB`, `LogisticRegression`, và `RandomForest` hoặc `LightGBM`.
  - Xuất `outputs/tables/model_comparison.csv` và vẽ biểu đồ (`fig_ch5_*.png`): Ma trận nhầm lẫn, đường ROC & PR so sánh các mô hình, Feature Importance.
  - **Phân tích lỗi (Error Analysis):** Phân tích mẫu dự đoán sai (FP/FN: user khó tính, phim cold-start, thể loại pha trộn).
- [ ] **D4c — Phân cụm khán giả (`clustering.py` + `04_clustering_graph.ipynb`):**
  - Tạo vector hồ sơ sở thích 18 thể loại cho từng user từ `data_loader.py`.
  - Chuẩn hóa bằng `StandardScaler` trước khi phân cụm.
  - Chọn số cụm `k` có căn cứ bằng **Elbow (WCSS)** và **Silhouette Score**.
  - So sánh **≥ 2 thuật toán**: `K-Means` vs `Agglomerative Clustering` (và/hoặc `DBSCAN`).
  - Xuất `outputs/tables/cluster_profiles.csv` và vẽ biểu đồ chân dung cụm (`fig_ch6_*.png`, heatmap thể loại × cụm / nhóm tuổi).
- [ ] **D4c — Đồ thị phim tương đồng (`movie_graph.py` + `04_clustering_graph.ipynb`):**
  - Xây dựng đồ thị bằng `NetworkX`: đọc `outputs/rules/association_rules.parquet` (nếu Track A chưa push thì dùng hàm fallback tạo cạnh đồng-thích từ `ratings.dat`, sau đó tự động chuyển sang file parquet).
  - Tính **Degree Centrality**, **Betweenness Centrality**, **PageRank** để tìm phim trung tâm & phim cầu nối; phát hiện cộng đồng (Louvain / Greedy Modularity).
  - Xuất `outputs/tables/graph_central_movies.csv` và vẽ biểu đồ mạng phim (`fig_ch6_*.png`).
- [ ] **D6 — Dashboard Streamlit 1 màn hình (`app/dashboard.py`):**
  - Giao diện 1 màn hình (`layout="wide"`), 4 thẻ KPI chính, bộ lọc tương tác (chọn phim để xem Top gợi ý theo luật kết hợp, thanh trượt chỉnh `min_sup`/`min_lift`, lọc cụm khán giả).
  - Đọc trực tiếp dữ liệu đã tính sẵn từ `outputs/` để demo 5 phút mượt mà.
- [ ] **Hỗ trợ bảo vệ:** Viết `docs/STUDY_GUIDE_D4C.md` giải thích rõ D4c (chọn `k`, chân dung cụm, độ đo đồ thị) cho Member D học để trả lời vấn đáp C1.

---

### Nhiệm Vụ Thành Viên Hỗ Trợ (Member C & Member D)

- **Member C:**
  - Viết báo cáo **Tóm tắt dành cho lãnh đạo (1 trang)**, **Chương 1 (D1)**, **Chương 2 (D2)**, **Chương 3 (D3)** dựa trên số liệu & biểu đồ từ `outputs/`.
  - Làm Slide phần 1 (Slide 1–7).
  - Chạy lại `notebooks/01_eda_preprocessing.ipynb` và học thuộc `docs/STUDY_GUIDE_D2_D3.md`.
- **Member D:**
  - Viết báo cáo **Chương 6 (D4c)**, **Chương 7 (D5–D6: trả lời 3 câu hỏi, khuyến nghị có số liệu, hạn chế)**, **Chương 8 (Kết luận)**, **Tài liệu tham khảo (IEEE/APA)**, **Phụ lục khai báo AI** (từ `docs/AI_USAGE_LOG.md`).
  - Định dạng toàn bộ báo cáo Word/PDF chuẩn Mục 5.2 (khổ A4, lề trái 3 cm, phải/trên/dưới 2 cm, Times New Roman 13, giãn dòng 1,3, đánh số trang giữa chân trang, 25–35 trang).
  - Làm Slide phần 2 (Slide 8–15), chạy lại `notebooks/04_clustering_graph.ipynb`, học thuộc `docs/STUDY_GUIDE_D4C.md` và đóng gói nộp file `BCCD_004759_<Lớp>_Nhom<XX>_PT10.zip`.

---

## 3. Lộ Trình Tiến Độ & Điểm Đồng Bộ (Sync Points)

| Giai đoạn | Mục tiêu | Điểm đồng bộ giữa Dev A & Dev B |
| :--- | :--- | :--- |
| **Phase 0 (Xong)** | Khung repo, `CLAUDE.md`, `ROADMAP.md`, `config.py`, `data_loader.py`, `download_data.py` | Cả 2 cùng pull `main` và chạy `python scripts/download_data.py` |
| **Phase 1 (Tuần 5–7)** | Dev A xong D2–D3; Dev B xong khung D4b (`nb_custom.py` + `classification.py`) | Không cần đợi nhau — push lên nhánh riêng |
| **Phase 2 (Tuần 8–12)** | Dev A xong D4a & xuất `association_rules.parquet`; Dev B xong D4b + D4c | **Sync Point duy nhất:** Dev A merge `association_rules.parquet` vào `main` |
| **Phase 3 (Tuần 13–14)** | Dev B cắm `association_rules.parquet` vào `movie_graph.py` & `dashboard.py`; C & D hoàn thiện báo cáo & slide | Kiểm tra đủ ≥ 10 biểu đồ chuẩn, đủ 8 chương báo cáo |
| **Phase 4 (Tuần 15)** | Chạy `pytest -v`, chạy lại toàn bộ 4 notebook không lỗi, luyện demo 5p + vấn đáp C1/C2 | Chốt bản nộp cuối trước ngày thi 7 ngày |
