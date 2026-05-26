# Phân tích lỗi:
# Khi working_days = 0, chương trình chỉ in cảnh báo
# nhưng không dừng vòng lặp hiện tại.
# Vì không có lệnh continue nên code vẫn chạy xuống phần
# tính thưởng và gửi email cho nhân viên 0 ngày công.

print("=== HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ===")

# Vòng lặp xử lý 3 nhân viên
for employee_number in range(1, 4):

    print("\n--- Đang xử lý nhân viên số", employee_number, "---")

    # Nhập số ngày công
    working_days = int(input("Nhập số ngày công trong tháng: "))

    # Kiểm tra nhân viên nghỉ cả tháng
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        continue

    # Tính tiền thưởng
    bonus_amount = working_days * 200000

    # Gửi email thông báo
    print("-> Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VND tiền thưởng!")

    print("----------------------------------------")

print("\nĐã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")