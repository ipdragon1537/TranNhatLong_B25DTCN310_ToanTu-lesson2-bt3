patient_name = input("Nhập họ tên: ").strip()
patient_age = int(input("Nhập tuổi: "))

if patient_name == "":
    print("Không hợp lệ")

elif patient_age < 0 or patient_age > 150:
    print("Không hợp lệ")

elif patient_age < 6:
    print("ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi.")
elif patient_age < 80:
    print("KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh.")
else:
    print("ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")

