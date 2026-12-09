# Báo cáo cá nhân · Day 23

- MSSV: 2A202603078
- Họ và tên: Trương Tuấn Vũ
- Tên nhóm: NHOM36

## Phần việc và bằng chứng

Phụ trách rà soát TODO-1/2 và các issue hồ sơ I-017–I-020. Bằng chứng: `ket-qua/issue_list.csv`, `lo/CAB-B01/hoso/manifest.csv` và `phieu_dong_y.csv`. Người kiểm chéo: Võ Nguyễn Thành Phát.

I-017 là clip real chưa có consent_id. I-018/I-019 cùng dùng phiếu C021 đã rút ngày 01/12/2026. I-020 dùng phiếu C045 có nguoi_tick=nhan_vien. Issue list ghi khóa dòng, cột và hướng tạm giữ clip tương ứng.

## Điều rút ra

Có mã phiếu chưa có nghĩa là dữ liệu được phép sử dụng: cần kiểm đúng người, đủ sáu tick, người tham gia tự tick và trạng thái chưa rút. Dữ liệu synthetic được miễn phiếu. Với phiếu đã rút, không tự sửa trạng thái để hết cờ; cần xử lý theo quy trình. Các clip đang có vấn đề đồng ý phải được giữ khỏi lô sử dụng cho đến khi xử lý xong.
