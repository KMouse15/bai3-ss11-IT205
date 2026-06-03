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

    choice = input("Chọn chức năng: ").strip()

    match choice:

        case "1":
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for i, product in enumerate(product_list, start=1):
                    print(
                        f"{i}. Mã SP: {product['product_id']} | "
                        f"Tên: {product['product_name']} | "
                        f"Giá: {product['price']} | "
                        f"Số lượng: {product['quantity']}"
                    )

        case "2":
            product_id = input("Nhập mã sản phẩm: ").strip().upper()

            is_duplicate = False

            for product in product_list:
                if product["product_id"] == product_id:
                    is_duplicate = True
                    break

            if is_duplicate:
                print("Mã sản phẩm bị trùng")
                continue

            product_name = input("Nhập tên sản phẩm: ").strip()

            price_text = input("Nhập giá sản phẩm: ")
            quantity_text = input("Nhập số lượng sản phẩm: ")

            if not price_text.isdigit() or not quantity_text.isdigit():
                print("Giá/Số lượng không hợp lệ")
                continue

            price = int(price_text)
            quantity = int(quantity_text)

            if price <= 0 or quantity <= 0:
                print("Giá/Số lượng không hợp lệ")
                continue

            product_list.append({
                "product_id": product_id,
                "product_name": product_name,
                "price": price,
                "quantity": quantity
            })

            print("Thêm sản phẩm thành công")

        case "3":
            product_id = input(
                "Nhập mã sản phẩm cần cập nhật: "
            ).strip().upper()

            found = False

            for product in product_list:
                if product["product_id"] == product_id:
                    found = True

                    product_name = input(
                        "Nhập tên sản phẩm mới: "
                    ).strip()

                    price_text = input("Nhập giá mới: ")
                    quantity_text = input("Nhập số lượng mới: ")

                    if not price_text.isdigit() or not quantity_text.isdigit():
                        print("Giá/Số lượng không hợp lệ")
                        break

                    price = int(price_text)
                    quantity = int(quantity_text)

                    if price <= 0 or quantity <= 0:
                        print("Giá/Số lượng không hợp lệ")
                        break

                    product["product_name"] = product_name
                    product["price"] = price
                    product["quantity"] = quantity

                    print("Cập nhật sản phẩm thành công")

                    break

            if not found:
                print(
                    "Không tìm thấy mã sản phẩm cần cập nhật!"
                )

        case "4":
            product_id = input(
                "Nhập mã sản phẩm cần xóa: "
            ).strip().upper()

            found = False

            for product in product_list:
                if product["product_id"] == product_id:
                    product_list.remove(product)
                    found = True
                    print("Xóa sản phẩm thành công")
                    break

            if not found:
                print(
                    "Không tìm thấy mã sản phẩm cần xoá!"
                )

        case "5":
            print("Thoát chương trình.")
            break

        case _:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập lại!"
            )
