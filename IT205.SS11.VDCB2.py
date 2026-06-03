# PHÂN TÍCH LỖI 

# Dictionary employee gồm các key:
# - "employee_id"
# - "full_name"
# - "department"
# - "status"

# Dòng sau gây lỗi: employee_id = employee[0]
# Vì dictionary truy cập dữ liệu bằng key, không truy cập bằng index như list
# Dictionary KHÔNG hỗ trợ: employee[0]
# Muốn lấy mã nhân viên "NV001": employee_id = employee["employee_id"]
# Dòng sau gây lỗi: full_name = employee["name"]
# Vì dictionary không có key "name"
# Key đúng để lấy họ tên nhân viên là: "full_name"
# Ví dụ: full_name = employee["full_name"]
# Dòng sau chưa cập nhật đúng trạng thái: employee["employee_status"] = "official"
# Vì key "employee_status" không tồn tại -> chương trình đang tạo key mới
# Key đúng cần cập nhật là: "status"
# Ví dụ: employee["status"] = "official"
# Dòng sau gây lỗi: employee.append("base_salary", 15000000)
# Vì dictionary không có phương thức append(), append() chỉ dùng cho list
# Muốn thêm dữ liệu mới vào dictionary: employee["base_salary"] = 15000000
# Dòng sau gây lỗi: del employee["team"]
# Vì dictionary không có key "team"
# Key đúng cần xóa là: "department"
# Ví dụ: del employee["department"]

# TRIỂN KHAI CODE SỬA LỖI

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# LẤY MÃ NHÂN VIÊN
employee_id = employee["employee_id"]

# LẤY HỌ TÊN NHÂN VIÊN
full_name = employee["full_name"]

# CẬP NHẬT TRẠNG THÁI NHÂN VIÊN
employee["status"] = "official"

# THÊM LƯƠNG CƠ BẢN
employee["base_salary"] = 15000000

# XÓA THÔNG TIN PHÒNG BAN
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)

print(
    "Thông tin nhân viên sau xử lý:",
    employee
)