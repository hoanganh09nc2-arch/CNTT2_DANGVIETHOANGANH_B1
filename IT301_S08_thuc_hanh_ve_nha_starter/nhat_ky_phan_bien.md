# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: ...............................  Mã sinh viên: ...............

Quyết định: **giữ** (đúng ở mọi trường hợp biên, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết, kết quả của test đó với bản của AI (xanh hay đỏ, dòng thông báo của pytest) và với bản em đã sửa.

| Hàm | Trường hợp biên em thử | Test em viết | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `remove_all` | Hai node khớp liền nhau ở giữa `["TB1","TB2","TB2","TB3"]` xóa `TB2` | `test_em_remove_all_adjacent` | Đỏ: `assert remove_all(...) == 2` sai (AI trả 1, node thứ hai còn sót lại) | **Sửa** | Dòng `prev = prev.next` chạy cả khi vừa xóa, nên nhảy qua node mới nối vào. Sửa: chỉ nhích `prev` trong nhánh `else` (khi node kế tiếp không bị xóa) | Xanh |
| `remove_all` | Node cuối khớp `["TB1","TB2"]` xóa `TB2` | `test_em_remove_all_tail` | Đỏ: `AttributeError: 'NoneType' object has no attribute 'next'` ở `while prev.next is not None` (xóa xong `prev` thành `None`); nếu không sập thì `tail` vẫn trỏ node đã xóa | **Sửa** | Cùng chỗ trên. Thêm `board.tail = prev` sau vòng lặp, vì `prev` dừng đúng ở node cuối thật | Xanh, `tail is head`, `size == 1` |
| `remove_all` | Khớp cả đầu và cuối `["TB1","TB2","TB1"]` | `test_em_remove_all_head` | Đỏ: `AttributeError` như trên | **Sửa** | Như trên | Xanh, `tail.value == "TB2"` |
| `remove_all` | Mọi node đều khớp; bảng rỗng | `test_em_remove_all_everything`, `test_em_remove_all_empty` | Xanh (đoạn xóa ở đầu và `tail = None` xử lý đúng) | Giữ phần này | Không sửa | Xanh |
| `count_with_prefix` | Mọi mã khớp; không mã nào khớp; bảng rỗng | `test_em_count_with_prefix_all_and_none` (bảng rỗng đã có trong test của AI) | Xanh | **Giữ** | Không sửa | Xanh |
| `oldest` | Bảng rỗng | `test_em_oldest_empty` | Đỏ: `AttributeError: 'NoneType' object has no attribute 'value'` ở `return board.tail.value` | **Sửa** | Thêm `if board.tail is None: return None` trước khi đọc `tail.value` | Xanh |

Kết quả cuối cùng của `python -m pytest -q test_ai_bang_tin.py`: 11 passed (4 test của AI + 7 test `test_em_`).

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Cả 4 test của AI chỉ thử các trường hợp "dễ" (node khớp không liền nhau, không ở cuối, bảng không rỗng) và chỉ kiểm tra `to_text()` hoặc `size`, không kiểm tra `tail`; không có test nào cho node khớp liền nhau, node khớp ở cuối hay bảng rỗng với `oldest`, nên các lỗi đó không bị lộ.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: gửi đề bài cùng các tệp starter cho trợ lý AI và nhờ làm Phần A, B, C (em cần tự ghi lại câu lệnh thật mình đã dùng).
- Chỗ không đồng ý và bằng chứng: không đồng ý với lời nhắn "chạy test đều xanh" của AI viết `ai_bang_tin.py`; bằng chứng là 4 test `test_em_` đỏ với bản của AI (xem bảng).
