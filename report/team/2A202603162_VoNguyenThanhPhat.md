# Báo cáo cá nhân · Day 23

- MSSV: 2A202603162
- Họ và tên: Võ Nguyễn Thành Phát
- Tên nhóm: NHOM36

## Phần việc và bằng chứng

Phụ trách checker OMS, TODO-6/7 và 12 issue OMS I-001–I-012. Bằng chứng: `ket-qua/issue_list.csv`, ảnh trong `ket-qua/issue/`, nhãn COCO, pose và sơ đồ ghế của CAB-B01. Người kiểm chéo: Trương Tuấn Vũ.

I-001 được đối chiếu ảnh OMS 3: ann=18 ngồi S4 nhưng gán S5. I-008 được đối chiếu ảnh OMS 38: ann=246 có hông ở S3 nhưng gán S4, trong khi dây đã gán S3. Hai issue đã cập nhật thành lỗi thật.

## Điều rút ra

Cờ đúng có thể cần sửa ở nơi khác: I-008 báo thiếu mặt nạ cùng ghế nhưng cần sửa seat của person, không vẽ thêm dây. Seat phải dựa trên hông và sơ đồ ghế, không theo đầu nghiêng. Trước khi chỉnh nhãn cần đối chiếu ảnh; giữ nguyên bộ dữ liệu đầu vào dùng nộp bài và ghi hướng xử lý trong issue list.
