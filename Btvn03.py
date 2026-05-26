# Khởi tạo danh sách đơn hàng ban đầu
order_list = ["GE001", "GE002", "GE003"]

while True:
    select = input("""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
Nhập lựa chọn của bạn: """)
    
    if select == "1":
        if len(order_list) < 1:
            print("Danh sách đơn hàng hiện đang trống.")
            continue

        print("\nDanh sách đơn hàng hiện tại:")
        for i, order in enumerate(order_list):
            print(f"{i + 1}. {order}")
            
    elif select == "2":
        new_order = input("Nhập mã đơn hàng mới: ").strip().upper()
        order_list.append(new_order)
        print("Thêm đơn hàng thành công!")
            
    elif select == "3":
        search_code = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
        found = False
        
        for i, order in enumerate(order_list):
            if order == search_code:
                found = True
                order_list.remove(order)
                print(f"Đã xóa thành công đơn hàng {search_code}!")
                break
                
        if not found:
            print("Không tìm thấy mã đơn hàng cần xóa!")
            
    elif select == "4":
        print("Thoát chương trình.")
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")