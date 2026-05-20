# Input: mã nv(str), họ tên(str), phòng ban(str)

# Output: In hồ sơ or hiện cảnh báo nếu dữ liệu sai

# Giải pháp:
# Dùng vòng lặp for chạy 3 lần
# Kiểm tra mã nhân viên và tên có rỗng hay chỉ toàn space không
# Nếu hợp lệ thì in hồ sơ

# Thuật toán: Lặp 3 lần -> Nhập thông tin 
# -> Kiểm tra dữ liệu -> Sai thì cảnh báo -> Đúng thì in hồ sơ

print("---------- HỆ THỐNG NHẬP LIỆU NHÂN SỰ ----------")

for employee_number in range(1, 4):

    print("Nhân viên số", employee_number)

    employee_id = input("Nhập mã nhân viên: ").strip()
    full_name = input("Nhập họ tên: ").strip()
    department = input("Nhập phòng ban: ")

    if employee_id == "" or full_name == "":
        print("[CẢNH BÁO] Dữ liệu tên không hợp lệ!")
        continue

    print("----------- HỒ SƠ NHÂN SỰ ------------")
    print("Mã NV:", employee_id)
    print("Họ tên:", full_name)
    print("Phòng ban:", department)

print("Đã hoàn thành nhập liệu!")   