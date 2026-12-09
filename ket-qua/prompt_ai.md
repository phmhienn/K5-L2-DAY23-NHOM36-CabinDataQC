# Nhờ trợ lý AI viết một quy tắc kiểm — mẫu 4 phần (Day 23 · chặng 4)

Quy tắc chọn: kiểm giá trị nhãn `gaze` trong TODO-3, hàm `todo3_dms_su_kien_vs_frame` tại `src/kiem_cabin.py`.

## Prompt chuẩn hóa để tái lập quy tắc

1. **Dữ liệu vào**: `dms/frames.csv` có các cột `clip`, `frame`, `eye`, `mouth`, `head`, `gaze`. Dữ liệu được nạp thành `L["frames"]`, mỗi clip chứa danh sách dòng; `frame` là số frame ở 30 fps. Dùng các mã clip giả danh hóa, không đọc ảnh/video.
2. **Quy tắc**: theo `GIA_TRI["gaze"]` trong `src/cabin_chuan.py`, nhãn gaze chỉ nhận `road`, `mirror`, `cluster`, `side`, `phone`. Giá trị rỗng hoặc khác danh sách này phải gắn cờ. So khớp chính xác, không tự đổi chữ hoa/thường hoặc đoán nhãn. Gộp các frame sai liền nhau bằng `gop_frame()`.
3. **Kết quả ra**: dùng `flag()` ghi `phan=dms`, `doi_tuong=clip`, `vi_tri=start-end` tính cả hai đầu, `quy_tac=gia_tri_khong_hop_le`, `muc=cao`, `bai=DMS`, `chi_tiet` nêu nhãn gaze ngoài tập giá trị. Giữ bảy cột report: `phan,doi_tuong,vi_tri,quy_tac,muc,bai,chi_tiet`; `main()` xuất CSV.
4. **Ràng buộc**: dùng thư viện chuẩn và hàm có sẵn; phần kiểm giá trị gaze dưới 15 dòng; không thêm dependency, không sửa dữ liệu đầu vào, không đọc ảnh/video. Tái sử dụng vòng kiểm `GIA_TRI` để nhất quán với các nhãn khác.

## Thử trước khi tin (nộp kèm)

Mỗi ca được chạy độc lập: clip `prompt_test`, frame `100`, `eye=open`, `mouth=closed`, `head=front`, không có sự kiện; chỉ thay `gaze`. Xóa danh sách cờ trước mỗi ca. Một frame `gaze=phone` chưa đủ ngưỡng 30 frame để yêu cầu sự kiện phone.

| Ca | Gaze đầu vào | Kỳ vọng | Thực tế |
| --- | --- | --- | --- |
| Sai 1 | Chuỗi rỗng | 1 cờ | 1 cờ |
| Sai 2 | `ROAD` | 1 cờ | 1 cờ |
| Sai 3 | `Phone` | 1 cờ | 1 cờ |
| Sai 4 | `unknown` | 1 cờ | 1 cờ |
| Sai 5 | `road\|phone` | 1 cờ | 1 cờ |
| Đúng 1 | `road` | 0 cờ | 0 cờ |
| Đúng 2 | `mirror` | 0 cờ | 0 cờ |
| Đúng 3 | `cluster` | 0 cờ | 0 cờ |
| Đúng 4 | `side` | 0 cờ | 0 cờ |
| Đúng 5 | `phone` | 0 cờ | 0 cờ |

Kết quả ngày 09/12/2026: bộ 5 ca sai sinh đủ **5 cờ**, tất cả đúng mã `gia_tri_khong_hop_le` và vị trí `100-100`; bộ 5 ca đúng sinh **0 cờ**. Tổng 10/10 ca đạt.

Bằng chứng chạy lại: `test_prompt_ai_five_invalid_and_five_valid_gaze` trong `tests/test_todos.py`.

```powershell
python -X utf8 -m unittest discover -s tests -p test_todos.py -k prompt_ai -v
```

Chỗ phải sửa code AI: riêng phần kiểm tập giá trị gaze không cần sửa sau bộ thử này; đã bổ sung test để lưu bằng chứng. Trong quá trình hoàn thiện 7 TODO, đã sửa TODO-2 để nhận giá trị nguồn `synth` thực tế của lab bên cạnh `synthetic`.

Giới hạn: bộ thử này kiểm giá trị nhãn gaze, chưa kiểm nhãn có đúng với hướng nhìn trong ảnh/video hay không.
