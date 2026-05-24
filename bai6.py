qty_laptop = 0
qty_phone = 0
qty_tablet = 0

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ KHO =====")
    print("1. Xem báo cáo tồn kho hiện tại")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn thấp")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        print("\n--- Báo cáo tồn kho ---")
        print(f"Laptop ({qty_laptop}): ", end="")
        for i in range(qty_laptop):
            print("*", end="")
        print()
        print(f"Phone ({qty_phone}): ", end="")
        for i in range(qty_phone):
            print("*", end="")
        print()
        print(f"Tablet ({qty_tablet}): ", end="")
        for i in range(qty_tablet):
            print("*", end="")
        print()

    elif choice == "2":
        print("\n--- Nhập kho ---")
        item = input("Chọn mặt hàng (1-Laptop, 2-Phone, 3-Tablet): ")
        while True:
            qty = int(input("Nhập số lượng: "))
            if qty < 0:
                print("Số lượng không hợp lệ. Vui lòng nhập lại.")
                continue
            break
        if item == "1":
            qty_laptop += qty
        elif item == "2":
            qty_phone += qty
        elif item == "3":
            qty_tablet += qty
        else:
            print("Mặt hàng không hợp lệ.")

    elif choice == "3":
        print("\n--- Xuất kho ---")
        item = input("Chọn mặt hàng (1-Laptop, 2-Phone, 3-Tablet): ")
        while True:
            qty = int(input("Nhập số lượng: "))
            if qty < 0:
                print("Số lượng không hợp lệ. Vui lòng nhập lại.")
                continue
            break
        if item == "1":
            if qty > qty_laptop:
                print("Không đủ hàng.")
            else:
                qty_laptop -= qty
        elif item == "2":
            if qty > qty_phone:
                print("Không đủ hàng.")
            else:
                qty_phone -= qty
        elif item == "3":
            if qty > qty_tablet:
                print("Không đủ hàng.")
            else:
                qty_tablet -= qty
        else:
            print("Mặt hàng không hợp lệ.")

    elif choice == "4":
        print("\n--- Cảnh báo hàng tồn thấp ---")
        if qty_laptop < 5:
            print("Laptop tồn kho thấp.")
        if qty_phone < 5:
            print("Phone tồn kho thấp.")
        if qty_tablet < 5:
            print("Tablet tồn kho thấp.")
        if qty_laptop >= 5 and qty_phone >= 5 and qty_tablet >= 5:
            print("Tất cả hàng hóa đều đủ tồn kho.")

    elif choice == "5":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")
