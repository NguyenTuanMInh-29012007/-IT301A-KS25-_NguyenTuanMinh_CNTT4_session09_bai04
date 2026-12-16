# Phân tích và thiết kế: lịch sử xem Galaxy Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|1 |Str |Danh sách mới nhất trước, hoặc cũ nhất trước, số mục |Lựa chọn không hợp lệ |
|2 |Str|Đã ghi tên phim vào lịch sử|Tên phim phải từ 1-40 ký tự, không rỗng, đủ 6 mục thì bỏ mục cũ nhất|
|3 |Không|Xóa mục vừa xem, in tên phim xóa|Lịch sử xem trống|
|4 |Str|Nhập mục cũ vào đầu lịch sử và in tên mục đã nhập |Kiểm tra tên phim, đủ 6 mục báo đủ, không nhập thêm mục cũ|
|5|Không|In "Tạm biệt!"|Không|

## 2. Luồng chương trình

Khởi tạo lịch sử mẫu 4 mục và lặp menu chính 1–5 cho đến khi thoát; mọi lỗi đều được xử lý để chương trình không dừng đột ngột:
    
    + Chức năng 1 (Xem lịch sử): Nhận lựa chọn 1 hoặc 2; chọn 1 in ngược từ tail (`to_text_backward`), chọn 2 in xuôi từ head (`to_text`), kèm `<n> mục`; sai báo Lựa chọn không hợp lệ

    + Chức năng 2 (Xem một phim): Kiểm tra độ dài tên phim ; nếu đã đủ 6 mục thì xóa head trước, sau đó thêm phim mới vào tail và in xác nhận

    + Chức năng 3 (Xóa mục vừa xem): Nếu lịch sử rỗng thì báo lỗi; nếu có mục thì xóa node ở tail, cập nhật tail mới, giảm size và in tên mục đã xóa

    + Chức năng 4 (Nhập mục cũ vào đầu): Kiểm tra độ dài tên phim trước; nếu đã đủ 6 mục thì báo lỗi không nhập thêm; nếu hợp lệ thì thêm vào trước head, cập nhật head mới và tăng size

    + Chức năng 5 (Thoát): In thông báo kết thúc và dừng vòng lặp

## 3. Sơ đồ prev, next
- `remove_first()` khi có 3 node: Chuyển con trỏ đầu sang node thứ hai, đặt liên kết trước của node đầu mới thành rỗng và giữ nguyên con trỏ cuối; node đầu cũ được gỡ bỏ

- `remove_first()` khi có 1 node: Chuyển con trỏ đầu sang rỗng, vì danh sách không còn node nào nên con trỏ cuối cũng chuyển thành rỗng và số lượng về 0

- `remove_last()` khi có 3 node: Chuyển con trỏ cuối lùi về node đứng trước, đặt liên kết sau của node cuối mới thành rỗng và giữ nguyên con trỏ đầu; node cuối cũ được gỡ bỏ

- `remove_last()` khi có 1 node: Chuyển con trỏ cuối sang rỗng, vì danh sách không còn node nào nên con trỏ đầu cũng chuyển thành rỗng và số lượng về 0

## 4. Danh sách đơn và danh sách đôi

| Thao tác | Danh sách đơn (Big-O) | Danh sách đôi (Big-O) | Ghi chú |
|---|---|---|---|
|add_ffirst() |O(1) |O(1) |Nối trực tiếp vvàoddauaf, nếu rỗng thì cập nhật cả head và tail cho phần tử mới thêm |
|add_last()|O(1)|O(1)|Danh sách đôi nối thêm liên kết trước trỏ về tail cũ|
|remove_first()|O(1)|O(1)|Danh sách đôi đặt liên kết trước của head mới thành rỗng|
|remove_last()|O(n)|O(1)|Danh sách đơn phải duyệt từ đầu tới sát cuối; danh sách đôi lùi thẳng qua liên kết trước của tail|

Bộ nhớ thêm mỗi node:
  - Danh sách liên kết đơn: Mỗi node lưu thêm 1 liên kết sau (next)
  - Danh sách liên kết đôi: Mỗi node lưu thêm 2 liên kết (trước và sau), tốn thêm 1 liên kết trên mỗi node so với danh sách liên kết đơn