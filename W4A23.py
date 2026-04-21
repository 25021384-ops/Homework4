n = int(input("nhap n: "))
S = 0
k = 0
while S + (k + 1) <= n:
    k = k + 1
    S = S + k
print(f"S({k})max khi k bằng {k}")