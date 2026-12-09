MAX_SHOWS = 5


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ContinueList:
    """Danh sách liên kết đơn có head và tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng A -> B -> None."""
        parts = []
        current = self.head

        while current is not None:
            parts.append(str(current.value))
            current = current.next

        return " -> ".join(parts + ["None"])

    def add_first(self, value):
        """Thêm chương trình vào đầu danh sách."""
        node = Node(value, self.head)
        self.head = node

        # Danh sách rỗng thì node mới cũng là tail.
        if self.tail is None:
            self.tail = node

    def add_last(self, value):
        """Thêm chương trình vào cuối danh sách."""
        node = Node(value)

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def count(self):
        """Đếm số chương trình trong danh sách."""
        total = 0
        current = self.head

        while current is not None:
            total += 1
            current = current.next

        return total

    def find(self, value):
        """Trả về vị trí của chương trình, không có thì trả None."""
        current = self.head
        index = 0

        while current is not None:
            if current.value == value:
                return index

            current = current.next
            index += 1

        return None

    def remove(self, value):
        """Xóa node đầu tiên có giá trị value."""
        if self.head is None:
            return False

        # Trường hợp cần xóa node đầu.
        if self.head.value == value:
            self.head = self.head.next

            if self.head is None:
                self.tail = None

            return True

        prev = self.head
        current = self.head.next

        # Tìm node cần xóa.
        while current is not None:
            if current.value == value:
                prev.next = current.next

                # Nếu xóa node cuối thì cập nhật tail.
                if current == self.tail:
                    self.tail = prev

                return True

            prev = current
            current = current.next

        return False


def make_list():
    """Có sẵn. Tạo danh sách 4 chương trình mẫu."""
    shows = ContinueList()

    for title in [
        "Cà phê sáng",
        "V-League vòng 5",
        "Thời sự 19h",
        "Phim tối thứ Bảy"
    ]:
        shows.add_last(title)

    return shows


def check_title(text):
    """Kiểm tra và chuẩn hóa tên chương trình."""
    if not isinstance(text, str):
        raise ValueError(
            "Tên chương trình phải có từ 1 đến 40 ký tự"
        )

    title = text.strip()

    if len(title) < 1 or len(title) > 40:
        raise ValueError(
            "Tên chương trình phải có từ 1 đến 40 ký tự"
        )

    return title


def watch(shows, text):
    """Mở chương trình, đưa lên đầu và giữ tối đa 5 chương trình."""
    title = check_title(text)

    # Nếu chương trình đã ở đầu thì không cần thay đổi.
    if shows.head is not None and shows.head.value == title:
        return None

    # Nếu chương trình đã tồn tại thì xóa vị trí cũ.
    shows.remove(title)

    # Đưa chương trình lên đầu.
    shows.add_first(title)

    # Nếu vượt quá giới hạn thì bỏ chương trình cuối.
    if shows.count() > MAX_SHOWS:
        oldest = shows.tail.value
        shows.remove(oldest)
        return oldest

    return None


def finish(shows, text):
    """Xóa chương trình đã xem xong."""
    title = check_title(text)

    if shows.remove(title):
        return title

    raise ValueError(
        f"Không có {title} trong danh sách xem tiếp"
    )


def next_show(shows):
    """Lấy chương trình ở đầu danh sách."""
    if shows.head is None:
        return None

    return shows.head.value
