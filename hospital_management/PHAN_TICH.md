# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT MEDCARE CLINIC

- **Họ tên:** Nguyễn Minh Hiếu 8
- **Lớp:** CNTT2
- **Link repository:** https://github.com/minhhieu110907/NguyenMinhHieu_B25DTCN240_test_DSA.git
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel64 Family 6 Model 154 Stepping 3 (GenuineIntel), Windows 11 (AMD64), Python 3.14.2

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng bệnh nhân chờ (FR-01, FR-05) | LinkedQueue (danh sách liên kết đơn có `head`, `tail`) | `enqueue` O(1), `dequeue` O(1), kiểm tra trùng O(n) | Thêm cuối và lấy đầu đều O(1), đúng nguyên tắc FIFO và không dùng mảng động bên trong | `list` của Python vì `pop(0)` tốn O(n) do phải dịch chuyển phần tử |
| Gọi khám luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) và biến đếm `_lien_tiep` | `goi_kham` O(1) | Tách riêng 2 mức ưu tiên, mỗi hàng giữ FIFO, kiểm soát tối đa 3 ca ưu tiên liên tiếp bằng biến đếm | Một hàng đợi duy nhất có sắp xếp lại mỗi lần thêm vì tốn O(n) hoặc O(n log n) và khó giữ quy tắc 3:1 |
| Bệnh nhân rời hàng chờ (FR-07) | Duyệt tuần tự trên `LinkedQueue` (`roi_hang`) | Tìm và gỡ node O(n) | Cập nhật trực tiếp con trỏ `head`, `tail`, `next` mà không cần tạo danh sách mới | `dict` hoặc `set` để tra cứu nhanh vì vi phạm ràng buộc C-03 và không giữ thứ tự hàng đợi |
| Lịch khám có Hoàn tác, Làm lại (FR-03) | `list` cho `ds_lich` và hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `dat_lich` O(n), `huy_lich` O(n), `hoan_tac`/`lam_lai` O(1) hoặc O(n) khi chèn/xoá vị trí | Stack lưu thao tác theo LIFO rất hợp với Hoàn tác/Làm lại; `list` giữ thứ tự lượt khám và hỗ trợ chèn lại đúng vị trí cũ | Lưu toàn bộ bản sao `ds_lich` mỗi bước vào stack vì tốn bộ nhớ O(n) cho mỗi thao tác |
| Danh sách 5 bệnh nhân vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` O(1) | Tự động loại phần tử cũ nhất khi đủ 5 người, giữ đúng thứ tự cũ trước mới sau | `list` vì khi đủ 5 phần tử phải `pop(0)` tốn thêm thao tác dịch phần tử |
| Tính viện phí theo bậc (FR-08) | Đệ quy trên danh sách cặp `(so_ngay_bac, don_gia)` | Độ sâu đệ quy O(k) với k là số bậc giá | Giải trực tiếp bài toán chia bậc từ đầu đến cuối bảng giá, đúng ràng buộc không dùng vòng lặp | Vòng lặp `for`/`while` hoặc `sum()` vì bị cấm trong yêu cầu FR-08 |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Chỉ tạo node mới và gắn trực tiếp vào sau `tail`. |
| LinkedQueue.dequeue | O(1) | Chỉ lấy giá trị ở `head` và dịch `head` sang node kế tiếp. |
| LinkedQueue.roi_hang | O(n) | Trường hợp xấu nhất phải duyệt hết n node để tìm giá trị cần bỏ. |
| LichKham.huy_lich | O(n) | Cần tìm vị trí mã bệnh nhân trong `ds_lich` và gọi `pop(index)` làm dịch các phần tử sau. |
| LichKham.hoan_tac (thao tác huỷ) | O(n) | Gọi `ds_lich.insert(vi_tri, ma_bn)` để khôi phục đúng vị trí cũ nên phải dịch tối đa n phần tử. |
| PhongKham.tiep_nhan | O(n) | Phải duyệt cả hai hàng đợi để kiểm tra mã bệnh nhân có bị trùng hay không. |
| PhongKham.goi_kham | O(1) | Chỉ kiểm tra rỗng, biến đếm `_lien_tiep`, gọi `dequeue()` và `append()` vào `deque`. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 671.8 | 8.0 | 1.4
40000 | 2685.8 | 10.4 | 1.6
80000 | 10568.9 | 19.0 | 3.0
```

Nhận xét: Khi `n` tăng gấp đôi, thời gian của `list.pop(0)` tăng khoảng 4 lần (từ 671.8 ms lên 2685.8 ms rồi 10568.9 ms) vì mỗi lần lấy đầu mảng đều phải dịch chuyển toàn bộ phần tử còn lại, nên tổng thời gian lấy hết là O(n^2). Trong khi đó, `LinkedQueue` và `deque` chỉ tăng xấp xỉ gần 1.5 đến 2 lần khi `n` gấp đôi, tức tăng tuyến tính O(n) do mỗi thao tác lấy đầu chỉ mất O(1). Với MedCare Clinic, cần dùng `LinkedQueue` (hoặc `deque`) cho hàng đợi và tuyệt đối tránh `list.pop(0)` khi số lượng bệnh nhân lớn.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_vien_phi | Đúng | O(n) | Duyệt một vòng qua `ds_ho_so` và cộng dồn `hs["vien_phi"]`, trả về 0 khi danh sách rỗng. |
| ai_bo_ho_so_da_kham | Sai | O(n^2) | Gọi `ds_ho_so.remove(hs)` ngay trong vòng lặp `for` làm thay đổi danh sách gốc và bỏ sót phần tử đứng ngay sau phần tử vừa xoá. |
| ai_dem_luot_kham | Đúng (nhưng chậm) | O(n^2) | Với mỗi mã lại tạo list `[cap[0] for cap in ket_qua]` và gọi `ds_ma_bn.count(ma)` nên mỗi bước tốn O(n). |
