def doi_ky_tu(chuoi):
    return chuoi.swapcase()
chuoi_dau_vao = input("nhap chuoi dau vao: ")
chuoi_dau_ra = doi_ky_tu(chuoi_dau_vao)
print(f"Chuỗi đầu vào: {chuoi_dau_vao}")
print(f"Chuỗi đầu ra:  {chuoi_dau_ra}")