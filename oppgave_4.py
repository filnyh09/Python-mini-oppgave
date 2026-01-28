Handleliste = []

vare = input("Skriv inn en vare du vil legge til i handlelisten for lan (eller 'ferdig' for å avslutte): ")
while vare.lower().strip() != "ferdig":
    Handleliste.append(vare)
    vare = input("Skriv inn en vare du vil legge til i handlelisten for lan (eller 'ferdig' for å avslutte): ")

print("Handleliste:")
nom = int(0)
for item in Handleliste:
    nom += 1
    print(f"{nom}. {item}")