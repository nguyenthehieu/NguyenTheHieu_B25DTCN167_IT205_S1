print("HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN")
patient_id_input = input("Nhập mã bệnh nhân: ")
temp_input = input("Nhập nhiệt độ cơ thể: ")
heart_input = input("Nhập nhịp tim: ")

temperature = float(temp_input)
heart_rate = int(heart_input)

print("\nKẾT QUẢ CHUẨN HÓA DỮ LIỆU")

print("Mã bệnh nhân:", patient_id_input)
print("\nNhiệt độ cơ thể:", temperature, "độ C")
print("=> Kiểu dữ liệu hệ thống ghi nhận:", type(temperature))
print("\nNhịp tim:", heart_rate, "nhịp/phút")
print("=> Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))