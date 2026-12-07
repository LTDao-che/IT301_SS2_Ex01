Phân tích và thiết kế: đơn giao trong ngày GHTK
1. Input / Output 
Chức năng	Dữ liệu nhập (kiểu)	          Kết quả in ra khi hợp lệ	Thông báo trong các bẫy
1			Khong co                      in ra danh sach don         Khong ton tai don
2			String(ma don, ten quan, ten)
            Number (tien)
3			string (ma don)
4			string                        so don
Menu			
2. Luồng chương trình
- khởi tạo make_orders trong main
- Menu lặp
+ gọi menu
+ hiện lựa chọn choice = input("Chọn chức năng (1-5): ").strip()
+ Lựa chọn số 1: gọi show_orders(orders).
+ Lựa chọn số 2: gọi add_menu(orders).
+ Lựa chọn số 3: gọi find_menu(orders).
+ Lựa chọn số 4: gọi district_menu(orders).
+ Lựa chọn số 5: in "Đã lưu ca làm việc. Tạm biệt!" và thoát khỏi vòng lặp
+ Lựa chọn khác sẽ in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và lặp lại menu.

3. Số lần so sánh của tra cứu
| Trường hợp  | 5 đơn mẫu | n đơn |
| Mã ở đầu    | 1         | 1     |
| Mã ở cuối   | 5         | n     |
| Mã không có | 5         | n     |
4. Big-O
| Chức năng   | Big-O thời gian | Lý do |
| Chức năng 1 | O(n)            | Duyệt qua toàn bộ (n) đơn để in danh sách và cộng tổng tiền thu hộ |
| Chức năng 2 | O(n)            | Phải duyệt kiểm tra trùng mã đơn trên danh sách (n) đơn hiện có trước khi thêm |
| Chức năng 3 | O(n)            | Tìm kiếm tuyến tính từ đầu danh sách, xấu nhất so sánh đủ (n) mã |
| Chức năng 4 | O(n)            | Duyệt qua tất cả (n) đơn để đếm số đơn khớp tên quận |