# Phân tích và thiết kế: lượt dùng mã khuyến mãi

## 1. Input / Output

| Phương thức | Đầu vào | Kết quả |
|---|---|---|
| add_code | code: str, max_uses: int | Chuỗi thêm thành công; trùng mã báo đã tồn tại; lượt <1 báo không hợp lệ |
| use | customer/code: str | Chuỗi áp dụng hoặc lỗi theo thứ tự: không tồn tại, đã dùng, hết lượt |
| remaining | code: str | Số lượt nguyên, mã lạ trả -1 |

Mọi mã được strip và upper trước khi tra cứu. Từ chối không thay đổi dữ liệu. Mỗi khách có thể dùng mã khác nhau, nhưng mỗi cặp khách+mã chỉ một lần.

## 2. Chạy tay kịch bản

| Lệnh | Còn XANH50 | Các cặp đã dùng | Thông báo |
|---|---:|---|---|
| add XANH50,2 | 2 | {} | Đã thêm mã XANH50 (2 lượt) |
| add xanh50,5 | 2 | {} | Mã đã tồn tại: XANH50 |
| add SANBAY,0 | 2 | {} | Số lượt không hợp lệ: 0 |
| use KH001 | 1 | {(KH001,XANH50)} | Áp dụng XANH50 cho KH001 (còn 1 lượt) |
| use kh001 | 1 | không đổi | KH001 đã dùng mã XANH50 |
| use KH002 | 0 | thêm (KH002,XANH50) | Áp dụng XANH50 cho KH002 (còn 0 lượt) |
| use KH003 | 0 | không đổi | Mã XANH50 đã hết lượt |
| use KH003,TET2026 | 0 | không đổi | Mã không tồn tại: TET2026 |

## 3. Thiết kế dữ liệu, khóa tuple

Dict `_remaining` ánh xạ mã chuẩn hóa tới lượt còn lại; set `_used` chứa tuple `(customer, code)`. Tra cứu/cập nhật cả hai O(1) trung bình. Tuple bất biến, hash được và biểu diễn cặp có thứ tự rõ ràng để dùng làm khóa set.

## 4. Thứ tự kiểm tra

Kiểm tra mã tồn tại, khách đã dùng, rồi lượt còn. Nếu mã đã hết và khách cũng đã dùng, thứ tự này vẫn trả thông báo đã dùng. Đặc tả yêu cầu thứ tự nhất quán để lý do từ chối không phụ thuộc cách triển khai.

## 5. Chi phí nếu dùng list

Dò danh sách khách đã dùng có thể cần O(m) so sánh mỗi yêu cầu. Với 100.000 yêu cầu xấp xỉ 5 tỷ phép so sánh trong trường hợp tăng dần (1+...+100.000), thay vì tra set trung bình O(1).

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả theo logic đã cài |
|---|---|---|
| Mã 2 lượt, hai khách khác nhau | cả hai thành công, còn 0 | như mong đợi |
| Cùng khách dùng lại mã | báo đã dùng, lượt giữ nguyên | như mong đợi |
| Mã lạ | báo không tồn tại, trả remaining -1 | như mong đợi |
| Mã viết thường/khoảng trắng | chuẩn hóa, trùng vẫn nhận diện | như mong đợi |
| Thêm mã trùng với giới hạn mới | báo tồn tại, không ghi đè | như mong đợi |
| max_uses = 0 | báo không hợp lệ | như mong đợi |

Kịch bản phụ: thêm mã M có 2 lượt; KH1 dùng thành công (còn 1); KH1 dùng lại bị từ chối (còn 1); KH2 dùng thành công (còn 0); KH3 bị báo hết lượt.

## 7. Độ phức tạp

| Phương thức | Thời gian trung bình | Bộ nhớ phụ |
|---|---|---|
| add_code | O(1) | O(1) mỗi mã mới |
| use | O(1) | O(1) mỗi lần thành công |
| remaining | O(1) | O(1) |
