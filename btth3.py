sender_name = ""
sender_phone = ""
pickup_address = ""

receiver_name = ""
receiver_phone = ""
delivery_address = ""

note = ""

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ VÀ CHUẨN HÓA ĐƠN GIAO HÀNG GRAB EXPRESS =====")
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú giao hàng")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    match choice:

        # =========================
        # CHỨC NĂNG 1
        # =========================
        case '1':

            sender_name = input("Nhập tên người gửi: ")
            if sender_name.strip() == "":
                print("Tên người gửi không được bỏ trống")
                continue

            sender_phone = input("Nhập số điện thoại người gửi: ")
            if sender_phone.strip() == "":
                print("Số điện thoại người gửi không được bỏ trống")
                continue

            pickup_address = input("Nhập địa chỉ lấy hàng: ")
            if pickup_address.strip() == "":
                print("Địa chỉ lấy hàng không được bỏ trống")
                continue

            receiver_name = input("Nhập tên người nhận: ")
            if receiver_name.strip() == "":
                print("Tên người nhận không được bỏ trống")
                continue

            receiver_phone = input("Nhập số điện thoại người nhận: ")
            if receiver_phone.strip() == "":
                print("Số điện thoại người nhận không được bỏ trống")
                continue

            delivery_address = input("Nhập địa chỉ giao hàng: ")
            if delivery_address.strip() == "":
                print("Địa chỉ giao hàng không được bỏ trống")
                continue

            note = input("Nhập ghi chú giao hàng: ")
            if note.strip() == "":
                print("Ghi chú giao hàng không được bỏ trống")
                continue

            print("\n===== BÁO CÁO THỐNG KÊ =====")

            print("Tên người gửi:")
            print(sender_name.strip().title())

            print("\nTên người nhận:")
            print(receiver_name.strip().title())

            print("\nĐịa chỉ lấy hàng:")
            print(" ".join(pickup_address.split()))

            print("\nĐịa chỉ giao hàng:")
            print(" ".join(delivery_address.split()))

            clean_note = note.strip()

            print("\nGhi chú giao hàng:")
            print(clean_note)

            print("\nĐộ dài ghi chú:")
            print(len(clean_note))

            print("\nSố lượng từ trong ghi chú:")
            print(len(clean_note.split()))

            print("\nGhi chú chữ thường:")
            print(clean_note.lower())

            print("\nGhi chú chữ hoa:")
            print(clean_note.upper())

        # =========================
        # CHỨC NĂNG 2
        # =========================
        case '2':

            order_code = input("Nhập mã đơn hàng: ")

            if order_code.strip() == "":
                print("Mã đơn hàng không được bỏ trống")
                continue

            original_code = order_code

            order_code = order_code.strip().upper()

            order_code = "-".join(order_code.split())

            if not order_code.startswith("GRAB-"):
                order_code = "GRAB-" + order_code

            print("\nMã đơn hàng ban đầu:")
            print(original_code)

            print("\nMã đơn hàng sau chuẩn hóa:")
            print(order_code)

        # =========================
        # CHỨC NĂNG 3
        # =========================
        case '3':

            if sender_phone.strip() == "":
                print("Chưa có thông tin số điện thoại người gửi")
                continue

            if receiver_phone.strip() == "":
                print("Chưa có thông tin số điện thoại người nhận")
                continue

            if not sender_phone.isdigit():
                print("Số điện thoại người gửi không hợp lệ")
                continue

            if len(sender_phone) != 10:
                print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
                continue

            if not receiver_phone.isdigit():
                print("Số điện thoại người nhận không hợp lệ")
                continue

            if len(receiver_phone) != 10:
                print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
                continue

            hidden_sender = (
                sender_phone[:3]
                + "*" * 5
                + sender_phone[-2:]
            )

            hidden_receiver = (
                receiver_phone[:3]
                + "*" * 5
                + receiver_phone[-2:]
            )

            print("SĐT người gửi:", hidden_sender)
            print("SĐT người nhận:", hidden_receiver)

        # =========================
        # CHỨC NĂNG 4
        # =========================
        case '4':

            if note.strip() == "":
                print("Chưa có ghi chú giao hàng để tìm kiếm")
                continue

            old_keyword = input("Nhập từ khóa cần tìm: ")
            new_keyword = input("Nhập từ khóa thay thế: ")

            count = note.count(old_keyword)

            if count == 0:
                print("Không tìm thấy từ khóa trong ghi chú giao hàng")
            else:
                note = note.replace(
                    old_keyword,
                    new_keyword
                )

                print(f"Số lần xuất hiện của từ khóa: {count}")

                print("Ghi chú giao hàng sau khi thay thế:")
                print(note)

        # =========================
        # CHỨC NĂNG 5
        # =========================
        case '5':
            print("Thoát chương trình")
            break

        # =========================
        # MENU KHÔNG HỢP LỆ
        # =========================
        case _:
            print("Lựa chọn không hợp lệ")