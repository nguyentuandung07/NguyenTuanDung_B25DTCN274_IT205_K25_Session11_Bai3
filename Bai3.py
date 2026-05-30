product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    choice = input("Vui lòng chọn chức năng (1-5): ").strip()

    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, product in enumerate(product_list, start=1):
                print(f"{index}. Mã SP: {product['product_id']} | "
                      f"Tên: {product['product_name']} | "
                      f"Giá: {product['price']} | "
                      f"Số lượng: {product['quantity']}")
                
    elif choice == "2":
        new_id = input("- Nhập mã sản phẩm: ").strip().upper()

        is_duplicate = any(p["product_id"] == new_id for p in product_list)
        if is_duplicate:
            print("Mã sản phẩm bị trùng")
            continue
            
        new_name = input("- Nhập tên sản phẩm: ").strip()
        
        try:
            new_price = int(input("- Nhập giá sản phẩm: "))
            new_qty = int(input("- Nhập số lượng sản phẩm: "))
            
            if new_price <= 0 or new_qty <= 0:
                print("Giá/Số lượng không hợp lệ")
                continue
        except ValueError:
            print("Giá/Số lượng không hợp lệ")
            continue
      
        product_list.append({
            "product_id": new_id,
            "product_name": new_name,
            "price": new_price,
            "quantity": new_qty
        })
        print("Thêm sản phẩm thành công")
        
    elif choice == "3":
        update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        
        target_product = next((p for p in product_list if p["product_id"] == update_id), None)
        
        if target_product:
            update_name = input("- Nhập tên sản phẩm mới: ").strip()
            
            try:
                update_price = int(input("- Nhập giá sản phẩm mới: "))
                update_qty = int(input("- Nhập số lượng sản phẩm mới: "))
                
                if update_price <= 0 or update_qty <= 0:
                    print("Giá/Số lượng không hợp lệ")
                    continue
            except ValueError:
                print("Giá/Số lượng không hợp lệ")
                continue
            
            target_product["product_name"] = update_name
            target_product["price"] = update_price
            target_product["quantity"] = update_qty
            print("Cập nhật sản phẩm thành công")
        else:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
            

    elif choice == "4":
        delete_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        
        target_product = next((p for p in product_list if p["product_id"] == delete_id), None)
        
        if target_product:
            product_list.remove(target_product)
            print(f"Xoá sản phẩm {delete_id} thành công")
        else:
            print("Không tìm thấy mã sản phẩm cần xoá!")
            
    elif choice == "5":
        print("Thoát chương trình.")
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")