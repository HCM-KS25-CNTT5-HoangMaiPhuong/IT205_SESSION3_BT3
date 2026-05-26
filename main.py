
for employee_number in range(1,4):
    print("--- Nhân viên số",employee_number,"---")
    id= input("Nhập mã nhân viên:")
    name = input("Nhập họ và tên sinh viên:")
    departments = input("Nhập phong ban công tác:")
    is_valid = True
    if (id == "" or id == " ") or ( name == "" or name == " "):
        print("Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        is_valid = False

    
    if is_valid:
        print("--- Phiếu hồ sơ điện tử ---")
        print("Mã nhân viên:",id)
        print("Tên nhân viên:",name)
        print("Phòng ban công tác:",departments)

