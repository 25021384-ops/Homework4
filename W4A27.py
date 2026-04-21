chuoi = input("nhap mot chuoi: ")
chieu_dai = 0
for _ in chuoi:
    chieu_dai += 1
so_tu = 0
for i in range(chieu_dai):
    if chuoi[i] != ' ':
        if i == 0 or chuoi[i-1] == ' ':
            so_tu += 1
print(f"so luong tu trong chuoi la: {so_tu}")