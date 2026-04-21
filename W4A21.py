n = int(input("nhap n: "))
so_tam = n
S = 0
while so_tam > 0:
    chu_so = so_tam % 10 
    S = S + chu_so
    so_tam = so_tam // 10
print(f"so chu so cua {so_tam} la: {S}")
