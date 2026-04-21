A = int(input("nhap A: "))
f1 = 1
f2 = 1
while f2 <= A:
    f_next = f1 + f2
    f1 = f2
    f2 = f_next
print(f"so fibonaci khong vuot qua {A} la: {f1}")
    