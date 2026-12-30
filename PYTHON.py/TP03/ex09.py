Ch = input("Donner une chaîne : ")

Ch = Ch.replace(" ", "").lower()

Inv = Ch[::-1]

if Ch == Inv:
    print("C'est un palindrome")
else:
    print("Ce n'est pas un palindrome")