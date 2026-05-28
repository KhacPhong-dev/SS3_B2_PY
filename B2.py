print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

for employee_number in range(1, 4):

    print("--- Đang xử lý nhân viên số", employee_number, "---")

    working_days = int(input("Nhập số ngày công trong tháng: "))

    # Trường hợp nghỉ cả tháng
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        print("--------------------------------------------------\n")
        continue

    # Chỉ chạy khi có ngày công
    bonus_amount = working_days * 200000

    print("→ Đã gửi Email: Chúc mừng nhận được",bonus_amount, "VNĐ tiền thưởng!")

    print("--------------------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")

# code của bài 2 không có lỗi gì quan trọng nhưng khi người không đi làm cả tháng thì sẽ vẫn được xét duyệt thưởng nên em bỏ qua trường hợp ngày đi làm bằng 0