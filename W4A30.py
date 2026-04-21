chuoi_dau_vao = input("Nhập: ")
danh_sach_so = chuoi_dau_vao.split(',')
so_thu_1 = int(danh_sach_so[0].strip())
so_thu_2 = int(danh_sach_so[1].strip())
so_thu_3 = int(danh_sach_so[2].strip())
tong = so_thu_1 + so_thu_2 + so_thu_3
print(f"Tổng: {tong}")