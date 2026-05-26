# input: lựa chọn menu, mã đơn hàng mới, mã đơn hàng cần xóa
# output: danh sách đơn hàng, danh sách đơn hàng mới, mã đơn hàng đã xóa,...

# giải pháp: sử dụng match case để bắt từng chức năng, sử dụng enumerate để hiển thị danh sách đơn hàng, append() đê thêm đơn hàng mới, remove để loại bỏ đơn hàng cần xóa

# luồng chương trình
# chọn chức năng
# case1: in ra kết quả
# case 2: nhập mã đơn mới -> thêm đơn hàng -> hiển thị kết quả
# case 3: nhập đơn hàng xóa -> xóa đơn hàng -> hiển thị thông báo xóa đơn hàng
# case 4 kết thúc chương trình
order_list = ["GE001", "GE002", "GE003"]

while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    
    choose = int(input("Nhập lựa chọn của bạn (1-4): "))

    match choose:
        case 1:
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for index, order_code in enumerate(order_list, start=1):
                    print(f"{index}. {order_code}")

        case 2:
            new_order = input("Nhập mã đơn hàng mới: ")
            cleaned_order = new_order.strip().upper()
            order_list.append(cleaned_order)
            print(f"danh sách đơn hàng mới: {order_list}")

        case 3:
            delete_id = input("Nhập mã đơn hàng cần xóa: ")
            delete_code = delete_id.strip().upper()

            if delete_code in order_list:
                order_list.remove(delete_code)
                print(f"Đã xóa thành công đơn hàng {delete_code}.")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")

        case 4:
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")