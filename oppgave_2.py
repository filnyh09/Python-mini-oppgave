try:
    poeng = int(input("skriv inn poengsumen din: "))
except ValueError:
    print("Du må skrive inn et heltall mellom 0 og 100.")

if poeng < 0 or poeng > 100:
    print("Ugyldig poengsum")
elif poeng < 35:
    print("Karakter: 1")
elif poeng < 50:
    print("Karakter: 2")
elif poeng < 65:
    print("Karakter: 3")
elif poeng < 80:
    print("Karakter: 4")
elif poeng < 90:
    print("Karakter: 5")
else:
    print("Karakter: 6")