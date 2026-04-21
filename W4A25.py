n = int(input("nhap n (nhap n == -1 de thoat ngay): "))
if n == -1:
    print("ban chua nhap so nao hop le khac -1 ca")
else:
    so_lon_nhat = n
    so_be_nhat = n
    while True:
       n = int(input("nhap so tiep theo(nhap -1 de dung): "))      
       if n == -1:
           break
       if n > so_lon_nhat:
           so_lon_nhat = n
       if n < so_be_nhat:
           so_be_nhat = n
print("qua trinh da dung")
print(f"so lon nhat trong day la: {so_lon_nhat}")
print(f"so be nhat trong day la: {so_be_nhat}")