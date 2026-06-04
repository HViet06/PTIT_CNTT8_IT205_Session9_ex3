"""
Phân tích
Input:
Người dùng nhập lựa chọn menu (chuỗi, cần kiểm tra hợp lệ)
Người dùng nhập mã đơn hàng (chuỗi, cần chuẩn hóa)

Output:
Hiển thị danh sách đơn hàng hiện tại
Thêm đơn hàng mới vào cuối danh sách
Xóa đơn hàng theo mã

Giải pháp
Dùng vòng lặp while True để hiển thị menu liên tục cho đến khi chọn thoát
Dùng strip() để loại bỏ khoảng trắng dư thừa, upper() để chuẩn hóa mã đơn hàng
Dùng append() để thêm đơn hàng mới
Dùng remove() để xóa đơn hàng theo giá trị, kết hợp kiểm tra if order in order_list
Dùng isdigit() để kiểm tra lựa chọn menu hợp lệ
"""


order_list = ["GE001", "GE002", "GE003"]
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    choice = input("Nhập lựa chọn (1-4): ").strip()
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    choice = int(choice)
    if choice == 1:
        if order_list:
            print("Danh sách đơn hàng hiện tại:")
            for i, order in enumerate(order_list, start=1):
                print(f"{i}. {order}")
        else:
            print("Danh sách đơn hàng hiện đang trống.")
    elif choice == 2:
        new_order = input("Nhập mã đơn hàng mới: ").strip().upper()
        order_list.append(new_order)
        print(f"Đã thêm đơn hàng {new_order} vào danh sách")
    elif choice == 3:
        del_order = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
        if del_order in order_list:
            order_list.remove(del_order)
            print(f"Đã xóa đơn hàng {del_order}.")
        else:
            print("Không tìm thấy mã đơn hàng cần xóa")
    elif choice == 4:
        print("Thoát")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
