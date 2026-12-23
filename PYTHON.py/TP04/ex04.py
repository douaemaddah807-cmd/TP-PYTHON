ch = input("Donner une chaine : ")
mot = input("Donner un motif : ")

for i in range(len(ch)):
    j = 0
    for j in range(len(mot)):
        if i+j >= len(ch) or ch[i+j] != mot[j]:
            break

    if j == len(mot)-1 and ch[i+j] == mot[j]:
        print("Motif trouve a la position", i)