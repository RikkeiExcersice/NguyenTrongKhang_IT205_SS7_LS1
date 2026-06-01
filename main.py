student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

# Chuẩn hóa dữ liệu
student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

# Hiển thị kết quả
print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)

# Trong Python, chuỗi (string) là kiểu dữ liệu bất biến (immutable). Điều đó có nghĩa là sau khi được tạo ra, nội dung của chuỗi không thể bị thay đổi trực tiếp.