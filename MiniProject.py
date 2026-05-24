Laptop = 0
Phone = 0
Tablet = 0

choose = 0

while choose != 5:
    print("================================")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    print("================================")

    choose = int(input("Nhập lựa chọn của bạn: "))

    match choose:
        case 1:
            print("\n=== BÁO CÁO TỒN KHO ===")

            print(f"Laptop: {Laptop}")
            print("Laptop:", "*" * Laptop)

            print(f"Phone: {Phone}")
            print("Phone:", "*" * Phone)

            print(f"Tablet: {Tablet}")
            print("Tablet:", "*" * Tablet)
        case 2:
            add_product = int(
                input("Bạn muốn nhập hàng nào (1-Laptop, 2-Phone, 3-Tablet): ")
            )

            amount_product = int(
                input("Bạn muốn nhập với số lượng bao nhiêu: ")
            )

            while amount_product < 0:
                print("Dữ liệu không được âm, vui lòng nhập lại")
                amount_product = int(
                    input("Bạn muốn nhập với số lượng bao nhiêu: ")
                )

            match add_product:
                case 1:
                    Laptop += amount_product
                    print("Đã nhập Laptop thành công")

                case 2:
                    Phone += amount_product
                    print("Đã nhập Phone thành công")

                case 3:
                    Tablet += amount_product
                    print("Đã nhập Tablet thành công")

                case _:
                    print("Mặt hàng không tồn tại")
        case 3:
            export_product = int(
                input("Bạn muốn xuất kho mặt hàng nào (1-Laptop, 2-Phone, 3-Tablet): ")
            )

            amount_export = int(
                input("Bạn muốn xuất kho với số lượng bao nhiêu: ")
            )

            while amount_export < 0:
                print("Dữ liệu không hợp lệ, vui lòng nhập lại")
                amount_export = int(
                    input("Bạn muốn xuất kho với số lượng bao nhiêu: ")
                )

            match export_product:
                case 1:
                    if amount_export > Laptop:
                        print("Không đủ hàng")
                    else:
                        Laptop -= amount_export
                        print("Xuất Laptop thành công")

                case 2:
                    if amount_export > Phone:
                        print("Không đủ hàng")
                    else:
                        Phone -= amount_export
                        print("Xuất Phone thành công")

                case 3:
                    if amount_export > Tablet:
                        print("Không đủ hàng")
                    else:
                        Tablet -= amount_export
                        print("Xuất Tablet thành công")

                case _:
                    print("Mặt hàng không tồn tại")
        case 4:
            print("\n=== CẢNH BÁO TỒN KHO ===")

            if Laptop < 10:
                print(f"Laptop sắp hết (còn {Laptop} sản phẩm)")

            if Phone < 10:
                print(f"Phone sắp hết (còn {Phone} sản phẩm)")

            if Tablet < 10:
                print(f"Tablet sắp hết (còn {Tablet} sản phẩm)")
        case 5:
            print("Đã thoát chương trình")
        
        case _:
            print("Lựa chọn không hợp lệ")