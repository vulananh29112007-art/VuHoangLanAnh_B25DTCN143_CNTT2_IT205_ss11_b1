# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
# product_code = product_info[1]
# lấy sai vị trí của mã sản phẩm, index của product_info bắt đầu từ 0 chứ không phải 1
# sửa lại
product_code = product_info[0]


# Lấy tên sản phẩm
# product_name = product_info[2]
# lấy sai vị trí của tên sản phẩm, tên sản phẩm index = 1 chứ không phải 2
# sửa
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
# product_length = product_info. length()
# đếm số phần tử sai
# sửa 
product_length = len(product_info)


# Cập nhật giá bán
# product_info[3] = 279000
# tuple là kiểu dữ liệu immutable nên không thể thay đổi update được phần tử bên trong
# sửa lại bằng cách gán lại toàn bộ phần tử
product_info = ("SP001", "Áo polo nam", "Size L", 279000)

print ("Mã sản phẩm:", product_code)
print ("Tên sản phẩm:", product_name)
print ("Số lượng thông tin sản phẩm:", product_length)
print ("Thông tin sản phẩm sau cập nhật:", product_info)