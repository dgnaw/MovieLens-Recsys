# Tài Liệu Ôn Vấn Đáp C1 — Giai Đoạn D2–D3 (Dành Cho Member C)

> **Dev A** cập nhật file này ngay khi hoàn tất `notebooks/01_eda_preprocessing.ipynb`.

## 1. Số liệu sức khỏe dữ liệu trước & sau xử lý
- *(Dev A điền bảng tóm tắt sau khi chạy `preprocessing.py`)*

## 2. Các quyết định xử lý chính & lý do
- Vì sao MovieLens 1M bảng gốc không có `NaN` nhưng vẫn cần xử lý thiếu trên ma trận thưa User × Movie?
- Vì sao cần chuẩn hóa điểm theo từng user (mean-centering / z-score)?
- Kết quả kiểm định χ² cho thấy gì?
- Chọn bao nhiêu chiều `TruncatedSVD` và giữ lại bao nhiêu % phương sai?

## 3. Câu hỏi giả định "Nếu thay đổi ... thì sao?"
- Nếu thay đổi ngưỡng lọc phim ít lượt đánh giá thì ảnh hưởng gì?
- Nếu thay điền 0 bằng điền trung bình user trước SVD thì kết quả khác thế nào?
