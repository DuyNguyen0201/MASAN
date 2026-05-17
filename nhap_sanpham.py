from data_manager import load_data, save_data
from datetime import datetime

def kiem_tra_ma_sp(data, ma_sp):
    for sp in data:
        if sp["ma_sp"] == ma_sp:
            return False
    return True

def nhap_du_lieu():
    data = load_data()
    print("\n--- NHẬP THÔNG TIN SẢN PHẨM ---")
    
    while True:
        ma_sp = input("Nhập Mã sản phẩm: ").strip()
        if not ma_sp:
            print("Lỗi: Mã sản phẩm không được để trống!")
            continue
        if not kiem_tra_ma_sp(data, ma_sp):
            print("Lỗi: Mã sản phẩm đã tồn tại, vui lòng nhập mã khác!")
            continue
        break

    ten_sp = input("Nhập Tên sản phẩm (VD: Nước mắm Chinsu Cá Hồi): ").strip()
    loai_sp = input("Nhập Loại sản phẩm: ").strip()
    
    while True:
        try:
            so_luong = int(input("Nhập Số lượng: "))
            if so_luong <= 0:
                print("Lỗi: Số lượng phải là số nguyên dương (> 0).")
                continue
            break
        except ValueError:
            print("Lỗi: Kiểu dữ liệu không hợp lệ. Vui lòng nhập số nguyên.")

    while True:
        try:
            gia_nhap = float(input("Nhập Giá nhập: "))
            if gia_nhap <= 0:
                print("Lỗi: Giá nhập phải là số dương (> 0).")
                continue
            break
        except ValueError:
            print("Lỗi: Kiểu dữ liệu không hợp lệ. Vui lòng nhập số.")

    while True:
        try:
            gia_ban = float(input("Nhập Giá bán: "))
            if gia_ban <= 0:
                print("Lỗi: Giá bán phải là số dương (> 0).")
                continue
            if gia_ban <= gia_nhap:
                print("Lỗi: Giá bán phải lớn hơn giá nhập.")
                continue
            break
        except ValueError:
            print("Lỗi: Kiểu dữ liệu không hợp lệ. Vui lòng nhập số.")

    while True:
        ngay_nhap = input("Nhập Ngày nhập hàng (dd/mm/yyyy): ").strip()
        try:
            # Kiểm tra định dạng ngày tháng
            datetime.strptime(ngay_nhap, "%d/%m/%Y")
            break
        except ValueError:
            print("Lỗi: Định dạng ngày tháng không hợp lệ. Vui lòng nhập theo định dạng dd/mm/yyyy.")

    san_pham = {
        "ma_sp": ma_sp,
        "ten_sp": ten_sp,
        "loai_sp": loai_sp,
        "so_luong": so_luong,
        "gia_nhap": gia_nhap,
        "gia_ban": gia_ban,
        "ngay_nhap": ngay_nhap
    }
    
    data.append(san_pham)
    save_data(data)
    print("\nThêm sản phẩm thành công!")
