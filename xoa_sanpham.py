from data_manager import load_data, save_data

def tim_san_pham_can_xoa(data, ma_sp):
    for i, sp in enumerate(data):
        if sp["ma_sp"] == ma_sp:
            return i
    return -1

def xoa_du_lieu():
    data = load_data()
    print("\n--- XÓA THÔNG TIN SẢN PHẨM ---")
    if not data:
        print("Kho hiện đang trống!")
        return

    ma_sp = input("Nhập Mã sản phẩm cần xóa: ").strip()
    index = tim_san_pham_can_xoa(data, ma_sp)
    
    if index != -1:
        xac_nhan = input(f"Bạn có chắc chắn muốn xóa sản phẩm '{data[index]['ten_sp']}'? (y/n): ").strip().lower()
        if xac_nhan == 'y':
            del data[index]
            save_data(data)
            print("Đã xóa sản phẩm thành công!")
        else:
            print("Hủy thao tác xóa.")
    else:
        print("Lỗi: Không tìm thấy sản phẩm với mã này.")
