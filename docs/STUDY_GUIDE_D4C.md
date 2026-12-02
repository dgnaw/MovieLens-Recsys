# Tài Liệu Ôn Vấn Đáp C1 — Giai Đoạn D4c (Dành Cho Member D)

> **Dev B** cập nhật file này ngay khi hoàn tất `notebooks/04_clustering_graph.ipynb`.

## 1. Phân cụm khán giả (Clustering)
- Vì sao bắt buộc phải `StandardScaler` trước khi chạy K-Means?
- Dựa vào đồ thị Elbow và Silhouette Score, vì sao chọn `k = ...`?
- So sánh kết quả K-Means và Agglomerative Clustering / DBSCAN.
- Chân dung (Persona) từng cụm khán giả gồm những đặc điểm nổi bật nào?

## 2. Đồ thị phim tương đồng (NetworkX)
- Nút và cạnh của đồ thị đại diện cho cái gì? Trọng số cạnh là gì?
- Ý nghĩa của **Degree Centrality**, **Betweenness Centrality**, và **PageRank** trong bài toán gợi ý phim?
- Những phim "cầu nối" (high betweenness) và cộng đồng phim (Louvain) mang lại phát hiện mới nào?

## 3. Câu hỏi giả định "Nếu thay đổi ... thì sao?"
- Nếu tăng hoặc giảm số cụm `k` thì Silhouette Score và tính diễn giải thay đổi ra sao?
- Nếu đổi ngưỡng lọc `lift` khi dựng cạnh đồ thị thì số thành phần liên thông thay đổi thế nào?
