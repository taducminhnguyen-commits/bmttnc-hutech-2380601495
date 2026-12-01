# Hàm kiểm tra số nhị phân có chia hết cho 5 không
def chia_het_cho_5(so_nhi_phan):
    return int(so_nhi_phan, 2) % 5 == 0

chuoi_so_nhi_phan = input("Nhập chuỗi số nhị phân (phân tách bởi dấu phẩy): ")
# Tách chuỗi, bỏ khoảng trắng thừa
so_nhi_phan_list = [so.strip() for so in chuoi_so_nhi_phan.split(',')]
so_chia_het_cho_5 = [so for so in so_nhi_phan_list if chia_het_cho_5(so)]
if len(so_chia_het_cho_5) > 0:
    print("Các số nhị phân chia hết cho 5 là:", ','.join(so_chia_het_cho_5))
else:
    print("Không có số nhị phân nào chia hết cho 5 trong chuỗi đã nhập.")
