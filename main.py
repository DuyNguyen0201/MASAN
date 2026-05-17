import sys
from nhap_sanpham import nhap_du_lieu
from xoa_sanpham import xoa_du_lieu
from capnhat_sanpham import cap_nhat_du_lieu
from timkiem_sanpham import timkiem_du_lieu

def hien_thi_menu():
    print("\n" + "="*50)
    print("  CHƯƠNG TRÌNH QUẢN LÝ KHO SẢN PHẨM MASAN CONSUMER")
    print("="*50)
    print("1. Nhập thông tin sản phẩm")
    print("2. Xóa thông tin sản phẩm")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Tìm kiếm thông tin sản phẩm")
    print("5. Thoát chương trình")
    print("="*50)

def main():
    while True:
        hien_thi_menu()
        lua_chon = input("Vui lòng chọn chức năng (1-5): ").strip()
        
        if lua_chon == '1':
            nhap_du_lieu()
        elif lua_chon == '2':
            xoa_du_lieu()
        elif lua_chon == '3':
            cap_nhat_du_lieu()
        elif lua_chon == '4':
            timkiem_du_lieu()
        elif lua_chon == '5':
            print("\nCảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
            sys.exit(0)
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 5.")

if __name__ == "__main__":
    main()
