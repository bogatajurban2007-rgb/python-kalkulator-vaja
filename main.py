def sestej(a, b):
    return a + b

def odstej(a, b):
    return a - b

def mnozi(a, b):
    return a * b

def deli(a, b):
    if b == 0:
        return "Napaka: Deljenje z nič ni mogoče!"
    return a / b

def potenciraj(a, b):
    return a ** b

def ostanek(a, b):
    return a % b

print("Pozdrav! Mini kalkulator")
print("1 = seštevanje")
print("2 = odštevanje")

izbira = input("Kaj želiš narediti? (1 ali 2): ")

if izbira == "1":
    x = float(input("Prvo število: "))
    y = float(input("Drugo število: "))
    print(f"Rezultat: {sestej(x, y)}")
elif izbira == "2":
    x = float(input("Prvo število: "))
    y = float(input("Drugo število: "))
    print(f"Rezultat: {odstej(x, y)}")

elif izbira == "3":
    x = float(input("Prvo število: "))
    y = float(input("Drugo število: "))
    print(f"Rezultat: {mnozi(x, y)}")

elif izbira == "4":
    x = float(input("Prvo število: "))
    y = float(input("Drugo število: "))
    print(f"Rezultat: {deli(x, y)}")

elif izbira == "5":
    x = float(input("Osnova: "))
    y = float(input("Eksponent: "))
    print(f"Rezultat: {potenciraj(x, y)}")

elif izbira == "6":
    x = float(input("Število: "))
    y = float(input("Deliš z: "))
    print(f"Rezultat ostanka: {ostanek(x, y)}")

else:
    print("Neveljavna izbira!")
