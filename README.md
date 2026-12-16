# Tìm đường trên bản đồ Hà Nội bằng thuật toán tìm kiếm

Tự cài đặt BFS, UCS, Greedy Best-First và A*, so sánh trên mạng đường thật (28.042 nút, 57.923 cạnh có hướng, tính cả đường một chiều).

**Dữ liệu:** © OpenStreetMap contributors, giấy phép ODbL, bản đầu năm 2018 từ Geofabrik. Bản đồ cũ nên không dùng để dẫn đường thật.

| Thuật toán | Số nút mở (trung bình) | Độ dài so với tối ưu | Thời gian (ms) |
|---|---|---|---|
| BFS | 14.636 | 1,180 | 6,6 |
| UCS | 14.752 | 1,000 | 19,5 |
| Greedy | 305 | 1,256 | 0,8 |
| **A\*** | **3.608** | **1,000** | **8,0** |

Trung bình trên 200 cặp điểm ngẫu nhiên cách nhau ít nhất 2 km. Heuristic là khoảng cách đường chim bay, không bao giờ lớn hơn đường thật nên A* luôn tối ưu. A* mở ít hơn UCS 76% số nút.

![Ví dụ](results/example.png)

**Hạn chế:** chỉ tính quãng đường, chưa tính tốc độ, tắc đường, cấm rẽ.

**Chạy:** `pip install -r requirements.txt`, `python benchmark.py`, `pytest`

**Ghi chú:** dự án có dùng Claude Code hỗ trợ viết mã.
