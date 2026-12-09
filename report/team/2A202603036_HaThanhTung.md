# Báo cáo cá nhân · Day 23

- MSSV: 2A202603036
- Họ và tên: Hà Thanh Tùng
- Tên nhóm: NHOM36

## Phần việc và bằng chứng

Phụ trách rà soát TODO-3/4/5 và các issue DMS I-013–I-016 trong `ket-qua/issue_list.csv`. Bằng chứng gồm `lo/CAB-B01/dms/events.csv`, `frames.csv` và các vị trí được ghi trong issue list. Người kiểm chéo: Đặng Minh Huy.

Các ca tiêu biểu: I-013 có start=269 nhưng end=120; I-014 chỉ dài 6 frame; I-015 chỉ có 3/63 frame mang nhãn yawn trong sự kiện; I-016 có gaze rỗng ở frame 300–304.

## Điều rút ra

Cờ phát hiện mâu thuẫn chưa chỉ ra ngay nhãn nào cần sửa. Với I-015, cần xem video để xác định sai ranh giới sự kiện hay sai nhãn mouth; không tự đổi start/end theo bảng. Với EAR, ngưỡng phải tính riêng từng clip và từng mắt; điểm mặt sai cũng có thể gây cờ. Phần kiểm video và ranh giới đúng cần được hoàn tất trước khi sửa dữ liệu làm việc.
