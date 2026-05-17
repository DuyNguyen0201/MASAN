from data_manager import load_data

def hien_thi_san_pham(sp):
    print("-" * 40)
    print(f"Mã sản phẩm: {sp['ma_sp']}")
    print(f"Tên sản phẩm: {sp['ten_sp']}")
    print(f"Loại sản phẩm: {sp['loai_sp']}")
    print(f"Số lượng: {sp['so_luong']}")
    print(f"Giá nhập: {sp['gia_nhap']:,.0f} VND")
    print(f"Giá bán: {sp['gia_ban']:,.0f} VND")
    print(f"Ngày nhập: {sp['ngay_nhap']}")
    print("-" * 40)

def timkiem_du_lieu():
    data = load_data()
    print("\n--- TÌM KIẾM THÔNG TIN SẢN PHẨM ---")
    if not data:
        print("Kho hiện đang trống!")
        return

    tu_khoa = input("Nhập Mã sản phẩm hoặc Tên sản phẩm cần tìm: ").strip().lower()
    ket_qua = []

    for sp in data:
        if tu_khoa in sp["ma_sp"].lower() or tu_khoa in sp["ten_sp"].lower():
            ket_qua.append(sp)

    if ket_qua:
        print(f"\nTìm thấy {len(ket_qua)} sản phẩm phù hợp:")
        for sp in ket_qua:
            hien_thi_san_pham(sp)
    else:
        print("Không tìm thấy sản phẩm nào phù hợp với từ khóa.")
