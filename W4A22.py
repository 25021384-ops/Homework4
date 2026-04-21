n = int(input("nhap n: "))
so_tam = n
dem_so_chan = 0
dem_so_le = 0
while so_tam > 0:
    chu_so = so_tam % 10
    if chu_so % 2 == 0:
        dem_so_chan = dem_so_chan + 1
    else:
        dem_so_le = dem_so_le + 1
    so_tam = so_tam // 10
print(f"so so chan cua {n} la: {dem_so_chan}")
print(f"so so le cua {n}: {dem_so_le}")