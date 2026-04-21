a = int(input("nhap a: "))
b = int(input("nhap b: "))
print(f"uoc chung cua {a} va {b} la: ")
gioi_han = a
if b < a:
    gioi_han = b
for i in range(1, gioi_han + 1):
    if a % i == 0 and b % i == 0:
        print(i)