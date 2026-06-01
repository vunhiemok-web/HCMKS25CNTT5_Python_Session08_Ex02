
# 1. Chức năng 1: Nhập dữ liệu sản phẩm và xem báo cáo thống kê

# Input:
#  Tên shop (String)
#  Tên sản phẩm (String)
#  Mô tả sản phẩm (String)
#  Danh mục sản phẩm (String)
#  Danh sách từ khóa (String, ngăn cách bởi dấu phẩy)

# Output:
#  Tên shop đã chuẩn hóa khoảng trắng
#  Tên sản phẩm viết hoa chữ cái đầu mỗi từ
#  Mô tả sản phẩm đã chuẩn hóa
#  Độ dài mô tả
#  Danh mục viết thường
#  Danh sách từ khóa đã chuẩn hóa
#  Số lượng từ khóa
#  Mô tả chữ thường
#  Mô tả chữ hoa


# 2. Chức năng 2: Chuẩn hóa tên shop

# Input:
#  Tên shop (String)

# Output:
#  Tên shop ban đầu
#  Tên shop sau chuẩn hóa

# Quy tắc:
#  strip()
#  lower()
#  thay khoảng trắng bằng dấu "-"
#  thêm tiền tố "shop-" nếu chưa có


# 3. Chức năng 3: Kiểm tra mã giảm giá

# Input:
#  Mã giảm giá (String)

# Output:
#  Thông báo hợp lệ hoặc lý do không hợp lệ

# Điều kiện:
#  Không rỗng
#  Không chứa khoảng trắng
#  Độ dài từ 6 đến 12 ký tự
#  Viết hoa toàn bộ
#  Chỉ gồm chữ cái và số
#  Bắt đầu bằng SALE


# 4. Chức năng 4: Tìm kiếm và thay thế từ khóa

# Input:
#  Từ khóa cần tìm
#  Từ khóa thay thế

# Output:
#  Số lần xuất hiện
#  Mô tả sau khi thay thế


# 5. Chức năng 5: Thoát

# Output:
#  Thoát chương trình


# II. ĐỀ XUẤT GIẢI PHÁP

# Sử dụng:

#  strip()      : loại bỏ khoảng trắng đầu cuối
#  title()      : viết hoa chữ cái đầu mỗi từ
#  lower()      : chuyển chữ thường
#  upper()      : chuyển chữ hoa
#  split()      : tách dữ liệu
#  replace()    : thay thế chuỗi
#  count()      : đếm số lần xuất hiện
#  isupper()    : kiểm tra viết hoa
#  isalnum()    : kiểm tra chữ và số

# Sử dụng:
#  while True để hiển thị menu
#  match-case hoặc if-elif để xử lý menu
#  try-except để bắt lỗi nhập menu không phải số


# III. THIẾT KẾ THUẬT TOÁN

# Bắt đầu chương trình

# Khai báo:
# shop_name = ""
# product_name = ""
# description = ""
# category = ""
# keywords = []
# coupon_list = []

# Lặp vô hạn:

#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu nhập không phải số:
#         Thông báo lỗi
#         Quay lại menu

#     Nếu lựa chọn = 1:
#         Nhập thông tin sản phẩm
#         Kiểm tra tên shop
#         Kiểm tra mô tả
#         Chuẩn hóa dữ liệu
#         Hiển thị báo cáo

#     Nếu lựa chọn = 2:
#         Nhập tên shop
#         Chuẩn hóa tên shop
#         Hiển thị kết quả

#     Nếu lựa chọn = 3:
#         Nhập mã giảm giá
#         Kiểm tra điều kiện
#         Nếu hợp lệ:
#             Thêm vào danh sách mã giảm giá
#             Hiển thị danh sách
#         Ngược lại:
#             Hiển thị lý do

#     Nếu lựa chọn = 4:
#         Kiểm tra đã có mô tả hay chưa
#         Nhập từ khóa cần tìm
#         Nhập từ khóa thay thế
#         Nếu tìm thấy:
#             Đếm số lần xuất hiện
#             Thay thế
#             Hiển thị kết quả
#         Ngược lại:
#             Thông báo không tìm thấy

#     Nếu lựa chọn = 5:
#         Thoát chương trình

#     Nếu ngoài khoảng 1-5:
#         Thông báo lựa chọn không hợp lệ

# Kết thúc


shop_name = ""
product_name = ""
description = ""
category = ""
keywords = []

coupon_list = []


def normalize_shop_name(shop):
    shop = shop.strip().lower()
    shop = "-".join(shop.split())

    if not shop.startswith("shop-"):
        shop = "shop-" + shop

    return shop


while True:
    print("\n===== MENU =====")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát")

    try:
        choice = int(input("Nhập lựa chọn: "))
    except ValueError:
        print("Lựa chọn không hợp lệ!")
        continue

    match choice:

        case 1:
            shop_name = input("Nhập tên shop: ")

            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue

            product_name = input("Nhập tên sản phẩm: ")
            description = input("Nhập mô tả sản phẩm: ")

            if description.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
                continue

            category = input("Nhập danh mục sản phẩm: ")
            keyword_input = input(
                "Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): "
            )

            shop_report = shop_name.strip()

            product_report = product_name.strip().title()

            description_report = description.strip()

            category_report = " ".join(
                category.strip().split()
            ).lower()

            keywords = [
                keyword.strip()
                for keyword in keyword_input.split(",")
                if keyword.strip() != ""
            ]

            print("\n===== BÁO CÁO THỐNG KÊ =====")

            print("Tên shop:", shop_report)
            print("Tên sản phẩm:", product_report)
            print("Mô tả:", description_report)

            print(
                "Độ dài mô tả:",
                len(description_report)
            )

            print(
                "Danh mục:",
                category_report
            )

            print(
                "Danh sách từ khóa:",
                keywords
            )

            print(
                "Số lượng từ khóa:",
                len(keywords)
            )

            print(
                "Mô tả chữ thường:",
                description_report.lower()
            )

            print(
                "Mô tả chữ hoa:",
                description_report.upper()
            )

        case 2:
            shop = input("Nhập tên shop: ")

            if shop.strip() == "":
                print("Tên shop không được bỏ trống")
                continue

            normalized_shop = normalize_shop_name(shop)

            print("\nTên shop ban đầu:", shop)
            print("Tên shop chuẩn hóa:", normalized_shop)

        case 3:
            coupon = input("Nhập mã giảm giá: ")

            if coupon == "":
                print("Mã giảm giá không được rỗng")

            elif " " in coupon:
                print("Mã giảm giá không được chứa khoảng trắng")

            elif len(coupon) < 6 or len(coupon) > 12:
                print("Mã giảm giá phải từ 6 đến 12 ký tự")

            elif not coupon.isupper():
                print("Mã giảm giá phải viết hoa toàn bộ")

            elif not coupon.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")

            elif not coupon.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng SALE")

            else:
                print("Mã giảm giá hợp lệ")

                coupon_list.append(coupon)

                print(
                    "Danh sách mã giảm giá hiện tại:"
                )

                for item in coupon_list:
                    print("-", item)

        case 4:
            if description.strip() == "":
                print(
                    "Chưa có mô tả sản phẩm. Vui lòng nhập dữ liệu sản phẩm trước."
                )
                continue

            find_keyword = input(
                "Nhập từ khóa cần tìm: "
            )

            replace_keyword = input(
                "Nhập từ khóa thay thế: "
            )

            count = description.count(find_keyword)

            if count > 0:
                new_description = description.replace(
                    find_keyword,
                    replace_keyword
                )

                print(
                    "Số lần xuất hiện của từ khóa:",
                    count
                )

                print(
                    "Mô tả sau khi thay thế:"
                )

                print(new_description)

            else:
                print(
                    "Không tìm thấy từ khóa trong mô tả sản phẩm"
                )

        case 5:
            print("Thoát chương trình")
            break

        case _:
            print(
                "Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5."
            )