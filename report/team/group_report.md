# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động (lô CAB-B01)

Người lập: Phạm Trọng Hiện Ngày: 09/12/2026 Guideline: Day21-DMS Gán nhãn và kiểm tra · Day22-OMS và kiểm tra

## 1. Máy quét gì

| Phần                                       | Số mục quét          | Số cờ | Cờ mức cao |
| ------------------------------------------ | -------------------- | ----- | ---------- |
| Hồ sơ (manifest, phiếu, chia tập, ma trận) | 354 dòng manifest    | 27    | 24         |
| DMS (frame, sự kiện, Bài 3)                | 8 clip / 2.880 frame | 19    | 16         |
| OMS (Bài 1, 2, 4)                          | 40 ảnh / 264 nhãn    | 12    | 12         |

## 2. Người xem gì

- Đã mở ảnh/video: 12 cờ OMS; đối chiếu bảng cho 4 cờ DMS và 4 cờ hồ sơ (cách chọn: tất cả cờ OMS mức cao + mẫu các phần còn lại; tổng 20 cờ).
- Trong số đã kiểm: 20 lỗi thật, 0 hợp lệ -> precision ước lượng = 100% trong mẫu kiểm.
- Mẫu kiểm tay ngoài cờ (ảnh/clip KHÔNG bị cờ): 0 mục, chưa kiểm -> chưa ước lượng được lỗi lọt.

## 3. Rủi ro đã biết (nói thật phần còn lọt)

- Loại lỗi script không thấy được: box lỏng, đối tượng thiếu nhãn
- Quy tắc còn báo nhầm nhiều: chưa xác định; EAR có thể lệch do điểm mặt sai, thiếu mặt nạ có thể do dây bị che.

## 4. Quyết định lô: Release / Hold / Rework

- Quyết định: Hold.
- Lý do (dẫn mã issue): I-017 thiếu phiếu; I-018/I-019 dùng phiếu đã rút; I-020 sai người tick; I-001/I-008 sai nhãn ghế; còn lỗi nhãn OMS/DMS tại I-002–I-007 và I-009–I-016.
- Việc phải xong trước khi gửi khách: xử lý clip có vấn đề đồng ý; sửa nhãn theo issue; kiểm các cờ còn lại và mẫu ngoài cờ; chạy lại QC và cập nhật báo cáo.
