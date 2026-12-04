# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| Kiểm tra mã vận đơn (1. Kiểm tra một mã) | Chuỗi mã vận đơn (str), có thể có dấu cách, gạch ngang, chữ thường | Mã <mã> hợp lệ. hoặc Mã <mã> sai chữ số kiểm tra. | Sai dạng (thiếu/thừa chữ số, không bắt đầu bằng JT, có chữ cái/ký tự lạ ở phần số): Lỗi: Mã vận đơn phải gồm JT và 10 chữ số |
| Kiểm tra mã vận đơn (2. Tính chữ số kiểm tra) | Chuỗi 9 chữ số đầu (str) | Mã đầy đủ: JT<10 chữ số> | Không đủ/dư 9 chữ số hoặc có ký tự không phải chữ số: Lỗi: Cần đúng 9 chữ số |
| Nhận đơn | Mã vận đơn (str) và tên người nhận (str) | Đã nhận <mã> cho <người nhận>. Có <số> đơn. | Sai dạng: Lỗi: Mã vận đơn phải gồm JT và 10 chữ số; Sai chữ số kiểm tra: Lỗi: Mã vận đơn sai chữ số kiểm tra; Trùng mã: Lỗi: Mã <mã> đã được nhận; Thiếu tên người nhận: Lỗi: Người nhận không được để trống |
| Kiểm tra lô mã của đối tác | Chuỗi các mã cách nhau bởi dấu phẩy (str) | Hợp lệ <a>/<n> mã. và (nếu có mã sai) Mã sai: <mã 1>, <mã 2>, ... | Lô rỗng: Hợp lệ 0/0 mã., không in Mã sai; Không có mã sai: chỉ in Hợp lệ <n>/<n> mã., không in Mã sai |
| Xem đơn đã nhận | Không cần nhập thêm | Danh sách từng đơn đã nhận (<stt>. <mã> \| <người nhận>) | Danh sách rỗng: in thông báo chưa có đơn nào được nhận |
| Thoát | Chọn 5 ở menu chính | Đã đóng ca nhận hàng. Tạm biệt! | Chọn sai menu phụ: Lựa chọn không hợp lệ.; Chọn sai menu chính: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo danh sách đơn hàng ban đầu bằng make_parcels() (gồm 3 đơn mẫu).
2. Vào vòng lặp chính của main():
   * In menu chính qua show_menu() và đọc lựa chọn (Chọn chức năng (1-5): ).
   * Nếu chọn "1": gọi check_menu(), đọc lựa chọn phụ (Chọn: ):
     * Nếu "1": đọc mã vận đơn, chuẩn hóa bằng normalize(), kiểm tra is_valid() rồi in kết quả hợp lệ hoặc sai chữ số kiểm tra.
     * Nếu "2": đọc 9 chữ số đầu, kiểm tra độ dài 9 và toàn chữ số, tính bằng check_digit() rồi in Mã đầy đủ: JT....
     * Nếu nhập khác "1" và "2": báo lỗi Lựa chọn không hợp lệ..
   * Nếu chọn "2": đọc mã vận đơn và tên người nhận, gọi receive(), in thông báo nhận thành công cùng tổng số đơn; nếu gặp lỗi thì in Lỗi: <thông báo> và giữ nguyên danh sách đơn.
   * Nếu chọn "3": đọc chuỗi lô mã, tách theo dấu phẩy (rỗng thì thành list rỗng), gọi invalid_codes(), in Hợp lệ <a>/<n> mã. và chỉ in Mã sai: ... khi có mã sai.
   * Nếu chọn "4": in danh sách các đơn đang có trong parcels.
   * Nếu chọn "5": in Đã đóng ca nhận hàng. Tạm biệt! và thoát vòng lặp.
   * Nếu chọn khác "1"-"5": in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5..
3. Mọi ValueError phát sinh trong thao tác đều được bắt và in Lỗi: <thông báo>, chương trình không dừng đột ngột.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
| --- | --- | --- | --- |
| clean | text == "" -> trả về "" | Xét ký tự đầu text\[0\]: bỏ qua nếu là ' ' hoặc '-', ngược lại viết hoa và nối với kết quả của clean(text\[1:\]) | Mỗi lần gọi cắt bỏ 1 ký tự (text\[1:\]), độ dài chuỗi giảm dần về 0 sau hữu hạn bước |
| luhn_sum | digits == "" -> trả về 0 | Xét chữ số cuối digits\[-1\]: nếu double là True thì nhân đôi (trừ 9 nếu lớn hơn 9), cộng với luhn_sum(digits\[:-1\], not double) | Mỗi lần gọi cắt bỏ 1 ký tự ở cuối (digits\[:-1\]), độ dài chuỗi giảm dần về 0 |
| invalid_codes | codes == \[\] -> trả về \[\] | Xét phần tử đầu codes\[0\].strip(): nếu lỗi dạng hoặc sai chữ số kiểm tra thì ghép vào đầu kết quả invalid_codes(codes\[1:\]), ngược lại lấy thẳng invalid_codes(codes\[1:\]) | Mỗi lần gọi cắt bỏ 1 phần tử đầu (codes\[1:\]), độ dài danh sách giảm dần về 0 |

Chạy tay luhn_sum("8402193752", False):

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
| --- | --- | --- | --- |
| 1 | '2' ("8402193752") | Không (False) | 2 |
| 2 | '5' ("840219375") | Có (True) -> 5 \* 2 - 9 | 1 |
| 3 | '7' ("84021937") | Không (False) | 7 |
| 4 | '3' ("8402193") | Có (True) -> 3 \* 2 | 6 |
| 5 | '9' ("840219") | Không (False) | 9 |
| 6 | '1' ("84021") | Có (True) -> 1 \* 2 | 2 |
| 7 | '2' ("8402") | Không (False) | 2 |
| 8 | '0' ("840") | Có (True) -> 0 \* 2 | 0 |
| 9 | '4' ("84") | Không (False) | 4 |
| 10 | '8' ("8") | Có (True) -> 8 \* 2 - 9 | 7 |
| 11 | Cơ sở "" | — | 0 |

Tổng các giá trị cộng từ tầng 11 lên tầng 1: 0 + 7 + 4 + 0 + 2 + 2 + 9 + 6 + 7 + 1 + 2 = 40.

## 4. Chi phí chép chuỗi khi cắt text\[1:\]

Khi gọi clean(text) trên chuỗi có độ dài n, mỗi bước đệ quy tạo lát cắt text\[1:\], text\[2:\], ..., text\[n-1:\] với số ký tự lần lượt là n - 1, n - 2, ..., 1.

* Tổng số ký tự phải chép khi cắt lát là (n - 1) + (n - 2) + ... + 1 = n \* (n - 1) / 2.
* Độ phức tạp thời gian là O(n^2) do tổng số thao tác chép chuỗi/nối chuỗi tăng theo bình phương độ dài chuỗi.
* Độ phức tạp không gian cấp phát chuỗi trung gian là O(n^2) (còn chiều sâu ngăn xếp đệ quy là O(n)).
