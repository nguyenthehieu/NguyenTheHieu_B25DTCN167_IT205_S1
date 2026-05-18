import random

ho_ten = input("Nhập tên bệnh nhân: ")
gioi_tinh = input("Nhập giới tính: ")
nam_sinh = input("Nhập năm sinh: ")
dien_thoai = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
trieu_chung = input("Nhập triệu chứng ban đầu: ")
chi_phi = input("Nhập chi phí khám: ")

nam_sinh = int(nam_sinh)
chi_phi = float(chi_phi)
ma_bn = f"BN{nam_sinh}random.randint(100, 999)"

print("\n--- THẺ BỆNH NHÂN ---")
print(f"Mã BN: {ma_bn}")
print(f"Tên: {ho_ten} ({type(ho_ten).__name__})")
print(f"Giới tính: {gioi_tinh} ({type(gioi_tinh).__name__})")
print(f"Năm sinh: {nam_sinh} ({type(nam_sinh).__name__})")
print(f"Điện thoại: {dien_thoai} ({type(dien_thoai).__name__})")
print(f"Email: {email} ({type(email).__name__})")
print(f"Triệu chứng: {trieu_chung} ({type(trieu_chung).__name__})")
print(f"Chi phí: {chi_phi} VND ({type(chi_phi).__name__})")