## 1. Input và Output

| Chức năng | Input | Output |
|---|---|---|
| make_list() | Không có | Danh sách 4 chương trình mẫu |
| add_first() | Tên chương trình | Thêm vào đầu danh sách |
| add_last() | Tên chương trình | Thêm vào cuối danh sách |
| count() | Danh sách | Số chương trình |
| find() | Tên chương trình | Vị trí hoặc None |
| remove() | Tên chương trình | True nếu xóa được, False nếu không có |
| watch() | Tên chương trình | Đưa lên đầu, trả tên chương trình bị bỏ hoặc None |
| finish() | Tên chương trình | Trả tên đã xóa, không có thì báo lỗi |
| next_show() | Danh sách | Tên ở đầu hoặc None |
| check_title() | Tên chương trình | Tên đã bỏ khoảng trắng hai đầu |

Tên chương trình phải có từ 1 đến 40 ký tự.

## 2. Sơ đồ danh sách liên kết

### 2.1. Trước khi mở lại chương trình ở cuối

```text
head                              tail
 |                                  |
 v                                  v
Cà phê -> V-League -> Thời sự -> Phim tối -> None
```

### 2.2. Sau khi mở lại Phim tối

Xóa node cuối, cập nhật tail về node đứng trước rồi thêm Phim tối vào đầu.

```text
head                                      tail
 |                                          |
 v                                          v
Phim tối -> Cà phê -> V-League -> Thời sự -> None
```

Danh sách vẫn có 4 chương trình, không bị mất node.

### 2.3. Khi mở chương trình thứ sáu

Trước khi thêm chương trình mới, danh sách có 5 chương trình:

```text
A -> B -> C -> D -> E -> None
                         ^
                         |
                        tail
```

Thêm chương trình F vào đầu:

```text
F -> A -> B -> C -> D -> E -> None
```

Danh sách vượt quá 5 chương trình nên xóa E ở cuối và cập nhật tail:

```text
head                         tail
 |                             |
 v                             v
F -> A -> B -> C -> D -> None
```

Chương trình bị bỏ là E.

## 3. Trường hợp biên của add_first và remove

| Trường hợp | add_first | remove |
|---|---|---|
| Danh sách rỗng | Node mới là head và tail | Trả False |
| Một node | Thêm node mới trước node cũ | Xóa thì head và tail bằng None |
| Trúng head | Thêm node vào trước head | Cập nhật head sang node tiếp theo |
| Trúng tail | Thêm node vào đầu, tail giữ nguyên | Cập nhật tail về node trước |
| Không có node cần tìm | Vẫn thêm vào đầu | Trả False |

## 4. Xử lý dữ liệu sai

- Tên trống: báo `Tên chương trình phải có từ 1 đến 40 ký tự`.
- Tên dài hơn 40 ký tự: báo cùng thông báo trên.
- Xem xong chương trình không có: báo `Không có <tên> trong danh sách xem tiếp`.
- Danh sách rỗng: next_show() trả về None.
- Menu sai: báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 5. Luồng chương trình

1. Tạo danh sách mẫu gồm 4 chương trình.
2. Hiển thị menu chính.
3. Chọn 1: in danh sách và số chương trình.
4. Chọn 2: nhập tên, kiểm tra và đưa chương trình lên đầu. Nếu vượt 5 chương trình thì bỏ chương trình cuối.
5. Chọn 3: hiển thị chương trình ở đầu danh sách.
6. Chọn 4: nhập tên và xóa chương trình đã xem xong.
7. Chọn 5: thoát chương trình.
8. Nếu dữ liệu sai, hiển thị lỗi và tiếp tục menu.

## 6. Độ phức tạp Big-O

Gọi n là số chương trình trong danh sách.

| Phương thức | Big-O | Giải thích |
|---|---|---|
| add_first() | O(1) | Thêm node vào đầu |
| add_last() | O(1) | Có tail nên không cần duyệt |
| count() | O(n) | Duyệt toàn bộ danh sách |
| find() | O(n) | Tìm chương trình theo tên |
| remove() | O(n) | Tìm node cần xóa |
| watch() | O(n) | Có thể phải tìm, xóa node và đếm danh sách |
| finish() | O(n) | Tìm và xóa chương trình |
| next_show() | O(1) | Lấy trực tiếp head |
