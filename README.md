# PHÂN TÍCH VÀ THIẾT KẾ — CIRCLE K CASH BOOK CLI

## 1. Dữ liệu

`make_book()` trả về bản sao 6 giao dịch mẫu; `OPENING = 2.000.000` (đồng).

| Mã | Loại | Số tiền | Số dư sau |
|---|---|---:|---:|
| GD001 | THU | 450.000 | 2.450.000 |
| GD002 | CHI | 120.000 | 2.330.000 |
| GD003 | THU | 980.000 | 3.310.000 |
| GD004 | CHI | 300.000 | 3.010.000 |
| GD005 | THU | 215.000 | 3.225.000 |
| GD006 | CHI | 75.000 | 3.150.000 |

Mỗi giao dịch là list con: `[mã giao dịch, "THU"/"CHI", số tiền (đồng)]`.

---

## 2. Input/Output từng chức năng

### Chức năng 1 — Xem sổ quỹ

- Input:
  - Lựa chọn phụ `1/2`.
  - Nếu chọn `2` → nhập `k`.
- Output:
  - `1`: mỗi dòng `MÃ | LOẠI | <số tiền>đ | số dư <số dư>đ`, tính số dư trong **một lượt duyệt**.
  - `2`: in tối đa `k` giao dịch gần nhất, mới nhất trước, **không** in số dư.
- Bẫy:
  - `k` không phải số nguyên dương: `Lỗi: Số giao dịch phải là số nguyên dương`.
  - Menu phụ sai: `Lựa chọn không hợp lệ.`

### Chức năng 2 — Ghi giao dịch

- Input: loại (THU/CHI, gõ thường được), số tiền.
- Output thành công: `Đã ghi <mã>. Số dư: <số dư>đ`.
- Bẫy:
  - Loại khác THU/CHI: `Lỗi: Loại giao dịch phải là THU hoặc CHI`.
  - Số tiền `0`, `-5`, `1.5`, chữ: `Lỗi: Số tiền phải là số nguyên dương`.
  - Chi vượt số dư: `Lỗi: Không đủ tiền trong quỹ: số dư <số dư>đ`, sổ giữ nguyên.
  - Chi đúng bằng số dư: cho phép, số dư về 0.

### Chức năng 3 — Báo cáo

- Input: lựa chọn `1/2`.
- Output:
  - `1`:
    - `Tổng thu: <tiền>đ`
    - `Tổng chi: <tiền>đ`
    - `Số dư: <tiền>đ` (tính từ OPENING)
  - `2`: các dòng top 3 khoản CHI lớn nhất (bằng nhau giữ thứ tự trong sổ); nếu không có khoản CHI nào in `Chưa có khoản chi nào.`
- Bẫy: menu phụ sai → `Lựa chọn không hợp lệ.`

### Chức năng 4 — Đo hiệu năng

- Output: bảng
