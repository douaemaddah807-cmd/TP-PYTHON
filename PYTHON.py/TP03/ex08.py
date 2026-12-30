Ch = input("Donner une chaîne : ")
Car = input("Donner un caractère : ")

C = 0
for i in Ch[i:i+len(Car)]:
    if i == Car:
        C += 1

print("Le nombre d'occurrences est :", C)