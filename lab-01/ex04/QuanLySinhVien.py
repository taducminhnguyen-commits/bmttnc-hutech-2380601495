from SinhVien import SinhVien


class QuanLySinhVien:
    def __init__(self):
        self.listSinhVien = []
        self._lastID = 0

    def generateID(self):
        # ID luôn tăng, không dùng lại ID của sinh viên đã xóa
        self._lastID += 1
        return self._lastID

    def soLuongSinhVien(self):
        return len(self.listSinhVien)

    def nhapDiem(self):
        while True:
            try:
                diem = float(input("Nhap diem cua sinh vien: "))
                if 0 <= diem <= 10:
                    return diem
            except ValueError:
                pass
            print("Diem phai la so tu 0 den 10.")

    def nhapThongTin(self):
        name = input("Nhap ten sinh vien: ")
        sex = input("Nhap gioi tinh sinh vien: ")
        major = input("Nhap chuyen nganh cua sinh vien: ")
        return name, sex, major, self.nhapDiem()

    def nhapSinhVien(self):
        thongTin = self.nhapThongTin()
        sv = SinhVien(self.generateID(), *thongTin)
        self.xepLoaiHocLuc(sv)
        self.listSinhVien.append(sv)

    def updateSinhVien(self, ID):
        sv = self.findByID(ID)
        if sv is None:
            print("Sinh vien co ID = {} khong ton tai.".format(ID))
            return False
        sv._name, sv._sex, sv._major, sv._diemTB = self.nhapThongTin()
        self.xepLoaiHocLuc(sv)
        return True

    def sortByID(self):
        self.listSinhVien.sort(key=lambda x: x._id)

    def sortByName(self):
        self.listSinhVien.sort(key=lambda x: x._name)

    def sortByDiemTB(self):
        self.listSinhVien.sort(key=lambda x: x._diemTB)

    def sortByMajor(self):
        self.listSinhVien.sort(key=lambda x: x._major.lower())

    def findByID(self, ID):
        for sv in self.listSinhVien:
            if sv._id == ID:
                return sv
        return None

    def findByName(self, keyword):
        return [sv for sv in self.listSinhVien
                if keyword.upper() in sv._name.upper()]

    def deleteById(self, ID):
        sv = self.findByID(ID)
        if sv is None:
            return False
        self.listSinhVien.remove(sv)
        return True

    def xepLoaiHocLuc(self, sv):
        if sv._diemTB >= 8:
            sv._hocLuc = "Gioi"
        elif sv._diemTB >= 6.5:
            sv._hocLuc = "Kha"
        elif sv._diemTB >= 5:
            sv._hocLuc = "Trung binh"
        else:
            sv._hocLuc = "Yeu"

    def showSinhVien(self, listSV):
        mau = "{:<6} {:<22} {:<8} {:<15} {:<8} {:<10}"
        print(mau.format("ID", "Name", "Sex", "Major", "Diem TB", "Hoc Luc"))
        for sv in listSV:
            print(mau.format(sv._id, sv._name, sv._sex, sv._major,
                             sv._diemTB, sv._hocLuc))
        print()

    def getListSinhVien(self):
        return self.listSinhVien
