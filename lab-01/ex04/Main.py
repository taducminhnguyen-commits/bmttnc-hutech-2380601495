from QuanLySinhVien import QuanLySinhVien


def nhapSo(thongBao):
    while True:
        try:
            return int(input(thongBao))
        except ValueError:
            print("Vui long nhap so nguyen.")


qlsv = QuanLySinhVien()
while True:
    print("\nCHUONG TRINH QUAN LY SINH VIEN")
    print("*************************MENU**************************")
    print("**  1. Them sinh vien.                               **")
    print("**  2. Cap nhat thong tin sinh vien boi ID.          **")
    print("**  3. Xoa sinh vien boi ID.                         **")
    print("**  4. Tim kiem sinh vien theo ten.                  **")
    print("**  5. Sap xep sinh vien theo diem trung binh.       **")
    print("**  6. Sap xep sinh vien theo ten chuyen nganh.      **")
    print("**  7. Hien thi danh sach sinh vien.                 **")
    print("**  0. Thoat                                         **")
    print("*******************************************************")

    key = nhapSo("Nhap tuy chon: ")
    if key == 0:
        print("\nBan da chon thoat chuong trinh!")
        break
    if key == 1:
        print("\n1. Them sinh vien.")
        qlsv.nhapSinhVien()
        print("\nThem sinh vien thanh cong!")
    elif key not in range(2, 8):
        print("\nKhong co chuc nang nay!")
        print("Hay chon chuc nang trong hop menu.")
    elif qlsv.soLuongSinhVien() == 0:
        print("\nDanh sach sinh vien trong!")
    elif key == 2:
        print("\n2. Cap nhat thong tin sinh vien.")
        if qlsv.updateSinhVien(nhapSo("Nhap ID: ")):
            print("\nCap nhat thanh cong!")
    elif key == 3:
        print("\n3. Xoa sinh vien.")
        ID = nhapSo("Nhap ID: ")
        if qlsv.deleteById(ID):
            print("\nSinh vien co id =", ID, "da bi xoa.")
        else:
            print("\nSinh vien co id =", ID, "khong ton tai.")
    elif key == 4:
        print("\n4. Tim kiem sinh vien theo ten.")
        qlsv.showSinhVien(qlsv.findByName(input("Nhap ten de tim kiem: ")))
    elif key == 5:
        print("\n5. Sap xep sinh vien theo diem trung binh.")
        qlsv.sortByDiemTB()
        qlsv.showSinhVien(qlsv.getListSinhVien())
    elif key == 6:
        print("\n6. Sap xep sinh vien theo ten chuyen nganh.")
        qlsv.sortByMajor()
        qlsv.showSinhVien(qlsv.getListSinhVien())
    elif key == 7:
        print("\n7. Hien thi danh sach sinh vien.")
        qlsv.showSinhVien(qlsv.getListSinhVien())
