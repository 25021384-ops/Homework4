chuoi_dau_vao = input("Nhập vào một chuỗi: ")
dem_hoa = 0
dem_thuong = 0
dem_so = 0
for ky_tu in chuoi_dau_vao:
    if ky_tu.isupper():      
        dem_hoa += 1
    elif ky_tu.islower():  
        dem_thuong += 1
    elif ky_tu.isdigit():    
        dem_so += 1
print(f"Số ký tự in hoa: {dem_hoa}")
print(f"Số ký tự in thường: {dem_thuong}")
print(f"Số ký tự số: {dem_so}")