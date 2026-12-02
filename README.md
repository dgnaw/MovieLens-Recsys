# MovieLens 1M — Phân Tích Hành Vi Xem Phim & Gợi Ý Dựa Trên Luật Kết Hợp (PT10)

Dự án báo cáo chuyên đề học phần **Phân tích và trực quan hóa dữ liệu (`004759`)**, Khoa Công nghệ thông tin, Trường Đại học Điện Lực.

## Cấu trúc dự án

- `CLAUDE.md` — Quy tắc kiến trúc, Data Contract và chuẩn kiểm thử cho quy trình làm việc song song.
- `ROADMAP.md` — Bảng phân công chi tiết cho 4 thành viên (Track A, Track B, Member C, Member D).
- `scripts/download_data.py` — Script tự động tải và giải nén bộ dữ liệu MovieLens 1M.
- `src/` — Mã nguồn mô-đun hóa theo từng giai đoạn CRISP-DM (gồm FP-Growth và Gaussian Naive Bayes tự cài đặt).
- `notebooks/` — 4 notebook chạy lại được từ đầu đến cuối tương ứng với Chương 2–6 của báo cáo.
- `app/dashboard.py` — Dashboard tương tác một màn hình xây dựng bằng Streamlit.
- `tests/` — Kiểm thử đối chiếu thuật toán tự cài đặt với `mlxtend` và `scikit-learn`.
- `outputs/` — Biểu đồ (300 DPI), bảng kết quả và tập luật kết hợp đã xuất.

## Hướng dẫn cài đặt và chạy lại từ đầu đến cuối

### 1. Tạo môi trường và cài thư viện

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Tải dữ liệu MovieLens 1M

```bash
python scripts/download_data.py
```

Dữ liệu sẽ được lưu tại `data/raw/ml-1m/` gồm 3 tệp: `ratings.dat`, `users.dat`, `movies.dat`.

### 3. Chạy kiểm thử đối chiếu thuật toán tự cài

```bash
pytest -v
```

### 4. Khởi chạy Dashboard Streamlit

```bash
streamlit run app/dashboard.py
```

## Nguồn dữ liệu & Tài liệu tham khảo

- F. M. Harper and J. A. Konstan (2015). *The MovieLens Datasets: History and Context*. ACM Transactions on Interactive Intelligent Systems (TiiS), 5(4), 1–19.
- S. Russell, P. Norvig (2022). *Artificial Intelligence: A Modern Approach*. Pearson.
- Lê Văn Phùng, Quách Xuân Trưởng (2017). *Khai phá dữ liệu*. NXB Thông tin và Truyền thông.
