# # Danh sách đơn hàng ban đầu
# express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# # Thêm đơn hàng mới vào cuối danh sách
# express_orders.append("GE104")

# # Chèn đơn hàng hỏa tốc vào đầu danh sách
# express_orders.insert(0, "GE100-FAST")

# # Sửa mã đơn hàng bị nhập sai
# express_orders[1] = "GE102-UPDATED"

# # Xóa đơn hàng bị khách hủy
# express_orders.pop(3)

# # Lấy đơn hàng đầu tiên ra để bắt đầu giao
# current_order = express_orders.pop()

# print("Danh sách đơn hàng còn lại:", express_orders)
# print("Đơn hàng đang giao:", current_order)

#sau khi chạy dòng lệnh express_orders.insert(0, "GE100-FAST")
#phần tử được chèn vào vị trí đầu tiên tất cả phần tử trong danh sách bị đẩy lùi lại 1 vị trí 
# do fixx cứng index 1 nên chương trình đè trực tiếp ge101 thay vì ge102
# sau khi chèn ge100-fast vao đầu danh sách ge102 - wrong năm ở index 2 
# không xóa vì nếu thao tác thêm sửa xóa thay đổi mảng index 3 sẽ sai mục tiêu 
# nếu muốn xóa ta dùng remove
# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# 1. Sửa mã đơn hàng bị nhập sai bằng cách tìm đúng index của giá trị đó
wrong_order_idx = express_orders.index("GE102-WRONG")
express_orders[wrong_order_idx] = "GE102-UPDATED"

# 2. Xóa đơn hàng bị khách hủy bằng giá trị (chính xác và an toàn hơn)
express_orders.remove("GE103-CANCEL")

# 3. Lấy đơn hàng ĐẦU TIÊN (Hỏa tốc) ra để bắt đầu giao
current_order = express_orders.pop(0)

# In kết quả
print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)