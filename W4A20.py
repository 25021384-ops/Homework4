n = int(input("nhap so nguyen duong n: "))
k = 0
la_so_dang_2_mu_k = False
while 2**k <= n:
    if n == 2**k:
        la_so_dang_2_mu_k = True
        break
    k = k + 1
if la_so_dang_2_mu_k == True:
   print(f"{n} la so dang 2**k")
else:
   print(f"{n} khong la so dang 2**k")