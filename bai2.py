shop_name = ""
product_name = ""
product_description = ""
category = ""
keywords = ""
discount_codes = ""

while True:

    print("\n+===========================================+")
    print("| HỆ THỐNG QUẢN LÝ SẢN PHẨM SHOPEE          |")
    print("+===========================================+")
    print("| 1. Nhập dữ liệu và xem báo cáo            |")
    print("| 2. Chuẩn hóa tên shop                     |")
    print("| 3. Kiểm tra mã giảm giá                   |")
    print("| 4. Tìm kiếm và thay thế từ khóa           |")
    print("| 5. Thoát                                  |")
    print("+===========================================+")

    choice = input("Chọn chức năng: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    # ==========================
    # CHỨC NĂNG 1
    # ==========================
    if choice == 1:

        shop_name = input("Nhập tên shop: ")

        if not shop_name.strip():
            print("Tên shop không được bỏ trống")
            continue

        product_name = input("Nhập tên sản phẩm: ")

        product_description = input("Nhập mô tả sản phẩm: ")

        if not product_description.strip():
            print("Mô tả sản phẩm không được rỗng")
            continue

        category = input("Nhập danh mục sản phẩm: ")

        keywords = input(
            "Nhập danh sách từ khóa (cách nhau bằng dấu phẩy): "
        )

        print("\n===== BÁO CÁO THỐNG KÊ =====")

        print(
            "Tên shop:",
            shop_name.strip()
        )

        print(
            "Tên sản phẩm:",
            product_name.strip().title()
        )

        description = product_description.strip()

        print(
            "Mô tả sản phẩm:",
            description
        )

        print(
            "Độ dài mô tả:",
            len(description)
        )

        print(
            "Danh mục:",
            category.strip().lower()
        )

        print(
            "Danh sách từ khóa:",
            keywords.strip()
        )

        print(
            "Số lượng từ khóa:",
            len(keywords.split(","))
        )

        print(
            "Mô tả chữ thường:",
            description.lower()
        )

        print(
            "Mô tả chữ hoa:",
            description.upper()
        )

    # ==========================
    # CHỨC NĂNG 2
    # ==========================
    elif choice == 2:

        if not shop_name.strip():
            print("Chưa có dữ liệu tên shop")
            continue

        new_shop = shop_name.strip().lower()
        new_shop = new_shop.replace(" ", "-")

        if not new_shop.startswith("shop-"):
            new_shop = "shop-" + new_shop

        print(
            "Tên shop ban đầu:",
            shop_name
        )

        print(
            "Tên shop chuẩn hóa:",
            new_shop
        )

    # ==========================
    # CHỨC NĂNG 3
    # ==========================
    elif choice == 3:

        code = input(
            "Nhập mã giảm giá: "
        ).strip()

        if code == "":
            print(
                "Mã giảm giá không được rỗng"
            )

        elif " " in code:
            print(
                "Mã giảm giá không được chứa khoảng trắng"
            )

        elif len(code) < 6 or len(code) > 12:
            print(
                "Mã giảm giá phải từ 6 đến 12 ký tự"
            )

        elif code != code.upper():
            print(
                "Mã giảm giá phải viết hoa toàn bộ"
            )

        elif not code.startswith("SALE"):
            print(
                "Mã giảm giá phải bắt đầu bằng SALE"
            )

        elif not code.isalnum():
            print(
                "Mã giảm giá chỉ được chứa chữ và số"
            )

        else:

            print(
                "Mã giảm giá hợp lệ"
            )

            if discount_codes == "":
                discount_codes = code
            else:
                discount_codes += ", " + code

            print(
                "Danh sách mã giảm giá:"
            )

            print(discount_codes)

    # ==========================
    # CHỨC NĂNG 4
    # ==========================
    elif choice == 4:

        if not product_description.strip():
            print(
                "Chưa có mô tả sản phẩm"
            )
            continue

        old_keyword = input(
            "Nhập từ khóa cần tìm: "
        )

        new_keyword = input(
            "Nhập từ khóa thay thế: "
        )

        count = product_description.count(
            old_keyword
        )

        if count == 0:

            print(
                "Không tìm thấy từ khóa"
            )

        else:

            new_description = (
                product_description.replace(
                    old_keyword,
                    new_keyword
                )
            )

            print(
                "Số lần xuất hiện của từ khóa:",
                count
            )

            print(
                "Mô tả sau khi thay thế:"
            )

            print(new_description)

    # ==========================
    # CHỨC NĂNG 5
    # ==========================
    elif choice == 5:

        print(
            "Thoát chương trình"
        )

        break