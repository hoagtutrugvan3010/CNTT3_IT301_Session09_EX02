# Phân tích và thiết kế: Xem tiếp FPT Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| xem danh sachs| |a->b->....->none rồi có <n>chương trình |rỗng  none và có 0 truong chình |
|mở trương chình|tên|Đang xem: <tên>. (+ Đã bỏ chương trình cũ nhất: <tên>. nếu vượt 5)|Tên trống / > 40 ký tự: Tên chương trình không hợp lệ.; mở lại tên đang ở đầu: không đổi, vẫn không trùng; mở lại tên ở cuối: tail lùi về nút trước; danh sách rỗng: head và tail cùng trỏ nút mới|
|Xem tiếp|không|Xem tiếp: <tên ở head>.|Rỗng: Danh sách xem tiếp đang trống.|
|Đánh dấu đã xem xong|tên|Đã xem xong: <tên>.|Không có: Không có chương trình này trong danh sách.; xóa nút duy nhất: head = tail = None; tên không hợp lệ: như chức năng 2|

## 2. Luồng chương trình
- list = make_list()
lặp:
    in menu
    đọc lựa chọn (hết dữ liệu nhập -> thoát)
    "1": in to_text(), in "Có n chương trình"
    "2": đọc tên; nếu không hợp lệ -> báo lỗi
         ngược lại dropped = watch(tên); in "Đang xem"; nếu dropped -> in "Đã bỏ ..."
    "3": nếu rỗng -> báo trống; ngược lại in tên ở head
    "4": đọc tên; nếu không hợp lệ -> báo lỗi
         nếu remove(tên) thành công -> in "Đã xem xong"; ngược lại báo không có
    "5": in tạm biệt, thoát
    khác: báo lựa chọn không hợp lệ
(mọi thao tác nằm trong try/except nên không dừng vì lỗi)

watch(tên):
    nếu head.data == tên: return None
    remove(tên)            # gỡ bản cũ nếu có
    add_first(tên)
    nếu size > 5: dropped = tail.data; remove(dropped); return dropped
    return None
## 3. Sơ đồ head, tail
head                         tail
 |                            |
 v                            v
[A] -> [B] -> [C] -> [D] -> None

Bước 1 – remove("D"): tìm D với previous = C; C.next = None; vì D là tail nên tail = C:

head              tail
 |                 |
 v                 v
[A] -> [B] -> [C] -> None          (D đã gỡ ra)

Bước 2 – add_first("D"): nút mới trỏ vào head cũ, head dời sang nút mới:

head                         tail
 |                            |
 v                            v
[D] -> [A] -> [B] -> [C] -> None
## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
|Danh sách rỗng | nút mới trỏ None; head = nút mới; vì tail là None nên tail = nút mới| |head = tail = nút mới, size = 1 |
|Một node|nút mới trỏ head cũ; head = nút mới; tail giữ nguyên|tail vẫn là nút cũ|
|Nhiều node|như trên|tail không đổi|

## 5. Big-O
