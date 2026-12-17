# NHẬT KÝ DÙNG AI – MINI PROJECT MEDCARE CLINIC

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity (Gemini) | Phiên làm việc cục bộ trên IDE | Hoàn thiện Phần 2 (`phong_kham.py`, `vien_phi.py`, `do_hieu_nang.py`, `ai_thong_ke.py`, `main.py`) và kiểm thử case biên |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_vien_phi | Giữ | `[{"ma_bn": "BN-1001", "vien_phi": 500000, "trang_thai": "da_kham"}, {"ma_bn": "BN-1002", "vien_phi": 950000, "trang_thai": "dang_kham"}]` trả về `1450000`; `[]` trả về `0` | Cộng dồn một lượt O(n), đúng kết quả và không sửa dữ liệu đầu vào |
| ai_bo_ho_so_da_kham | Sửa | `[{"ma_bn": "BN-1001", "vien_phi": 500000, "trang_thai": "da_kham"}, {"ma_bn": "BN-1002", "vien_phi": 500000, "trang_thai": "da_kham"}, {"ma_bn": "BN-1003", "vien_phi": 950000, "trang_thai": "dang_kham"}]` -> hàm cũ trả sai `['BN-1002', 'BN-1003']` và làm danh sách gốc còn 2 phần tử; bản sửa `bo_ho_so_da_kham` trả đúng `['BN-1003']` và giữ nguyên 3 phần tử ở đầu vào | Vừa lặp vừa `remove()` làm nhảy chỉ số nên sót `BN-1002` và làm hỏng danh sách gốc; sửa bằng cách tạo list mới với độ phức tạp O(n) |
| ai_dem_luot_kham | Giữ | `['BN-1001', 'BN-1002', 'BN-1001', 'BN-1003', 'BN-1001']` trả về `[('BN-1001', 3), ('BN-1002', 1), ('BN-1003', 1)]` | Trả về đúng kết quả và đúng thứ tự xuất hiện đầu tiên; tuy nhiên độ phức tạp O(n^2) nên chỉ phù hợp với dữ liệu nhỏ trong ngày |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- Trường hợp kiểm tra chuỗi số Unicode khi nhập dữ liệu: khi kiểm thử hàm `PhongKham.tiep_nhan` và chức năng 9 trong `main.py` với dữ liệu biên `"²"`, `"0"`, `"11"`, `"-1"`, `"abc"`, nếu chỉ dùng `.isdigit()` của Python thì `"²".isdigit()` trả về `True` nhưng ép kiểu hoặc kiểm tra khoảng sẽ dễ gặp lỗi hoặc lệch thông báo. Do đó đã bổ sung kiểm tra đồng thời `s.isascii() and s.isdigit()` (kết hợp `strip()` và kiểm tra `isinstance(..., bool)`) để đảm bảo chỉ nhận số nguyên ASCII hợp lệ trong khoảng 1–10 (mức độ) và 1–90 (số ngày).
- Trường hợp kiểm tra quy tắc gọi khám 3 ưu tiên + 1 thường và hàng đợi rỗng: chạy thử tiếp nhận 5 ca ưu tiên (`UT-0001` đến `UT-0005`, mức 7) và 2 ca thường (`TH-0001`, `TH-0002`, mức 6), kết quả gọi khám ra đúng thứ tự `UT-0001, UT-0002, UT-0003, TH-0001, UT-0004, UT-0005, TH-0002`, danh sách `gan_day` giữ 5 người gần nhất và khi cả hai hàng rỗng thì trả về `None` không phát sinh lỗi.
