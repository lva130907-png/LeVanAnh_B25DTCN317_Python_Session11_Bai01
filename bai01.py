""" 
    - Tuple product_info ban đầu có 4 phần tử.
    - "SP001" nằm ở index 0.
    - product_code = product_info[1] sai vì index 1 là "Áo polo nam".
    - "Áo polo nam" nằm ở index 1.
    - product_name = product_info[2] sai vì index 2 là "Size L".
    - product_length = product_info.length() lỗi vì tuple không có hàm length().
    - Muốn đếm số phần tử dùng len().
    - product_info[3] = 279000 không hợp lệ vì tuple không cho phép thay đổi phần tử.
    - Tuple không cho phép sửa trực tiếp phần tử.
    - Muốn cập nhật giá từ 299000 thành 279000 phải tạo tuple mới
 """

# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length =len(product_info)

# Cập nhật giá bán
new_product_info = ("SP001", "Áo polo nam", "Size L") + (279000,)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", new_product_info)