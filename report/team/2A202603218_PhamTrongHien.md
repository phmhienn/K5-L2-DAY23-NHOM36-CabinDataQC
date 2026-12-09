# Báo cáo cá nhân · Day 23

- MSSV: 2A202603218
- Họ và tên: Phạm Trọng Hiện
- Tên nhóm: NHOM36

## Phần việc và bằng chứng

Phụ trách setup, tích hợp 7 TODO với hỗ trợ của AI, chạy kiểm thử, sinh report và tổng hợp hồ sơ prompt AI. Bằng chứng: `src/kiem_cabin.py`, `tests/test_todos.py`, `ket-qua/report_CAB-B01.csv` và `ket-qua/prompt_ai.md`.

Kết quả của phiên bản nhóm trên CAB-L01: precision bắt buộc 83,9%, recall 100%. Report CAB-B01 có 58 cờ. Bộ thử nhãn gaze gồm 5 ca sai sinh 5 cờ và 5 ca đúng sinh 0 cờ. Người kiểm chéo: Hà Thanh Tùng.

## Điều rút ra

Code AI cần được thử với cả dữ liệu sai và hợp lệ. TODO-2 phải nhận giá trị `synth` thực tế của lab để không bỏ lọt synthetic trong test. Các test giá trị gaze chỉ kiểm đúng tập nhãn, chưa chứng minh hướng nhìn đúng trong video.
