N = int(input("Donner un entier N : "))

for n in range(2, N + 1):

   c=0

   for i in range(1, n+1):
       if n % i == 0:
            c =c + 1
       if c == 2:
        print(n)        
