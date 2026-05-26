branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False] 


choice = 0

while choice != 4:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (không đạt chỉ tiêu)")
    print("Thoát chương trình")
    print("="*48)
    choice = int(input("Nhập lựa chọn của bạn (1-4): "))

    # Chức năng 1:
    if choice == 1:
        print("\n--- THÔNG KÊ CƠ SỞ NỔI BẬT ---")
        print(f"{'Tên Cơ Sở':<25} | {'Doanh Thu':<15} | {'Trạng Thái':<10}")
        print("-"*55)
        for i in range(len(branch_names)):
            name = branch_names[i]
            revenue = daily_revenues[i]
            is_passed = target_achieved[i]

            status = "Đạt" if is_passed else "Không Đạt"

            print(f"{name:<25} | {revenue:<15} | {status:<10}")
        print("-"*55)
        total_revenue = sum(daily_revenues)
        print(f"=> TỔNG DOANH THU TOÀN VÙNG: {total_revenue:,} VND")

    # Chức năng 2:
    elif choice == 2:
        print("\n--- THỐNG KE CƠ SỞ NỔI BẬT ---")
        # doanh thu max
        max_revenue = max(daily_revenues)
        max_index = daily_revenues.index(max_revenue)
        max_branch = branch_names[max_index]

        # Doanh thu min
        min_revenue = min(daily_revenues)
        min_index = daily_revenues.index(min_revenue)
        min_branch = branch_names[min_index]

        print(f"Cơ sở có doanh thu CAO NHẤT: {max_branch} ({max_revenue:,} VND)")
        print(f"Cơ sở có doanh thu THẤP NHẤT: {min_branch} ({min_revenue:,} VND)")

    # Chức năng 3:
    elif choice == 3:
        failed_branches = []
        for i in range(len(branch_names)):
            if target_achieved[i] == False:
                failed_branches.append(branch_names[i])
        
        print("\n--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---")
        print(failed_branches)
