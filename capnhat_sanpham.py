from data_manager import load_data, save_data
from datetime import datetime

def tim_kiem_san_pham(data, ma_sp):
    for i, sp in enumerate(data):
        if sp["ma_sp"] == ma_sp:
            return i
    return -1

def cap_nhat_du_lieu():
    data = load_data()
    print("\n--- CẬP NHẬT THÔNG TIN SẢN PHẨM ---")
    if not data:
        print("Kho hiện đang trống!")
        return

    ma_sp = input("Nhập Mã sản phẩm cần cập nhật: ").strip()
    index = tim_kiem_san_pham(data, ma_sp)

    if index == -1:
        print("Lỗi: Không tìm thấy sản phẩm với mã này.")
        return

    sp = data[index]
    print("\nNhập thông tin mới (nhấn Enter để giữ nguyên thông tin cũ):")
    
    ten_sp = input(f"Tên sản phẩm ({sp['ten_sp']}): ").strip()
    if ten_sp:
        sp['ten_sp'] = ten_sp

    loai_sp = input(f"Loại sản phẩm ({sp['loai_sp']}): ").strip()
    if loai_sp:
        sp['loai_sp'] = loai_sp

    while True:
        so_luong_str = input(f"Số lượng ({sp['so_luong']}): ").strip()
        if not so_luong_str:
            break
        try:
            so_luong = int(so_luong_str)
            if so_luong <= 0:
                print("Lỗi: Số lượng phải là số nguyên dương (> 0).")
                continue
            sp['so_luong'] = so_luong
            break
        except ValueError:
            print("Lỗi: Kiểu dữ liệu không hợp lệ. Vui lòng nhập số nguyên.")

    # Cập nhật giá nhập
    gia_nhap_moi = sp['gia_nhap']
    while True:
        gia_nhap_str = input(f"Giá nhập ({sp['gia_nhap']}): ").strip()
        if not gia_nhap_str:
            break
        try:
            gia_nhap_moi = float(gia_nhap_str)
            if gia_nhap_moi <= 0:
                print("Lỗi: Giá nhập phải là số dương (> 0).")
                gia_nhap_moi = sp['gia_nhap'] # Reset
                continue
            sp['gia_nhap'] = gia_nhap_moi
            break
        except ValueError:
            print("Lỗi: Kiểu dữ liệu không hợp lệ. Vui lòng nhập số.")
            gia_nhap_moi = sp['gia_nhap']

    # Cập nhật giá bán
    while True:
        gia_ban_str = input(f"Giá bán ({sp['gia_ban']}): ").strip()
        if not gia_ban_str:
            if sp['gia_ban'] <= gia_nhap_moi:
                 print(f"Lỗi: Giá bán hiện tại ({sp['gia_ban']}) <= Giá nhập mới ({gia_nhap_moi}). Vui lòng nhập giá bán mới lớn hơn.")
                 continue
            break
        try:
            gia_ban_moi = float(gia_ban_str)
            if gia_ban_moi <= 0:
                print("Lỗi: Giá bán phải là số dương (> 0).")
                continue
            if gia_ban_moi <= gia_nhap_moi:
                print("Lỗi: Giá bán phải lớn hơn giá nhập.")
                continue
            sp['gia_ban'] = gia_ban_moi
            break
        except ValueError:
            print("Lỗi: Kiểu dữ liệu không hợp lệ. Vui lòng nhập số.")

    # Cập nhật ngày
    while True:
        ngay_nhap_str = input(f"Ngày nhập hàng ({sp['ngay_nhap']}): ").strip()
        if not ngay_nhap_str:
            break
        try:
            datetime.strptime(ngay_nhap_str, "%d/%m/%Y")
            sp['ngay_nhap'] = ngay_nhap_str
            break
        except ValueError:
            print("Lỗi: Định dạng ngày tháng không hợp lệ. Vui lòng nhập theo định dạng dd/mm/yyyy.")

    data[index] = sp
    save_data(data)
    print("\nCập nhật sản phẩm thành công!")
