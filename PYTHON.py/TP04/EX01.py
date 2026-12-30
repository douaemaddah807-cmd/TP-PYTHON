N=int(input("saiser un nombre:"))
for n in range(1, N + 1):
   a=n//2
   s=0
   for i in range(1, a + 1):
         if n % i == 0:
                s = s + i
   if s==N :
        print("cest un mobre parfait")
  