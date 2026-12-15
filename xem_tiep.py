"""FPT Play - Danh sách "Xem tiếp" cài bằng danh sách liên kết đơn (head, tail).

Các hàm nghiệp vụ KHÔNG gọi input() / print(); việc nhập xuất nằm ở main.py.
"""

MAX_ITEMS = 5      # số chương trình tối đa trong hàng Xem tiếp
MAX_NAME_LEN = 40  # độ dài tối đa của tên chương trình


# ---------------------------------------------------------------- Có sẵn
class Node:
    """Một nút của danh sách liên kết đơn."""

    def __init__(self, data, next=None):
        self.data = data   # tên chương trình
        self.next = next   # nút kế tiếp (None nếu là nút cuối)


def to_text(head):
    """Chuyển danh sách thành chuỗi 'A -> B -> C -> None'."""
    parts = []
    current = head
    while current is not None:
        parts.append(str(current.data))
        current = current.next
    parts.append("None")
    return " -> ".join(parts)
# ------------------------------------------------------------ Hết có sẵn


class ContinueList:
    """Hàng Xem tiếp: head = vừa mở gần nhất, tail = lâu không mở nhất."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # ---- thao tác cơ bản trên danh sách liên kết ----
    def add_first(self, name):
        """Thêm vào đầu danh sách. Danh sách rỗng thì tail cũng trỏ vào nút mới."""
        node = Node(name, self.head)
        self.head = node
        if self.tail is None:      # bẫy 2: danh sách rỗng
            self.tail = node
        self.size += 1

    def remove(self, name):
        """Xóa nút đầu tiên có tên `name`. Trả về True nếu xóa được, False nếu không có."""
        previous = None
        current = self.head
        while current is not None and current.data != name:
            previous = current
            current = current.next
        if current is None:        # không có chương trình này
            return False

        if previous is None:       # trúng head
            self.head = current.next
        else:
            previous.next = current.next

        if current is self.tail:   # trúng tail: lùi tail về nút trước (bẫy 1)
            self.tail = previous   # nếu là nút duy nhất thì previous = None

        self.size -= 1
        return True

    def contains(self, name):
        """Kiểm tra chương trình có trong danh sách không."""
        current = self.head
        while current is not None:
            if current.data == name:
                return True
            current = current.next
        return False

    def peek(self):
        """Tên chương trình ở đầu (None nếu rỗng)."""
        if self.head is None:
            return None
        return self.head.data

    # ---- nghiệp vụ ----
    def watch(self, name):
        """Mở một chương trình: đưa lên đầu, không trùng, tối đa MAX_ITEMS.

        Trả về tên chương trình bị bỏ (cũ nhất) nếu vượt giới hạn, ngược lại None.
        """
        if self.head is not None and self.head.data == name:
            return None            # bẫy 3: đã ở đầu, không làm gì
        self.remove(name)          # nếu đã có thì gỡ ra trước (không trùng)
        self.add_first(name)

        if self.size > MAX_ITEMS:
            dropped = self.tail.data
            self.remove(dropped)   # tail là nút cuối nên chỉ xóa đúng nó
            return dropped
        return None

    def finish(self, name):
        """Đánh dấu đã xem xong: xóa khỏi hàng. True nếu có, False nếu không có."""
        return self.remove(name)

    def count(self):
        """Số chương trình hiện có."""
        return self.size

    def to_text(self):
        """Chuỗi biểu diễn danh sách."""
        return to_text(self.head)


def make_list():
    """Danh sách mẫu gồm 4 chương trình (đầu -> cuối)."""
    continue_list = ContinueList()
    # thêm từ cuối lên đầu để thứ tự đầu -> cuối đúng như đề
    for name in ["Phim tối thứ Bảy", "Thời sự 19h", "V-League vòng 5", "Cà phê sáng"]:
        continue_list.add_first(name)
    return continue_list


def is_valid_name(name):
    """Tên hợp lệ: không trống (sau khi bỏ khoảng trắng đầu/cuối) và không quá 40 ký tự."""
    return 0 < len(name.strip()) <= MAX_NAME_LEN
