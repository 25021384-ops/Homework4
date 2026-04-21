chuoi = input("nhap mot chuoi: ")
chieu_dai = len(chuoi)
tu_dau_tien = ""
da_gap_chu_cai = False
for i in range(chieu_dai):
    if chuoi[i] != ' ':
        tu_dau_tien += chuoi[i]
        da_gap_chu_cai = True
    else: 
        if da_gap_chu_cai == True:
            break
print(f"chu cai dau tien la: {tu_dau_tien}")