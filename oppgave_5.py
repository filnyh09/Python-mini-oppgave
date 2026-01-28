Forbute_ord = ["and", "gås", "kyling"]
text = input("skriv en text: ")
text_lista = text.split()
send = bool(True)

for item in text_lista:
    if item.lower().strip() in Forbute_ord:
        send = bool(False)
        break
if send:
    print("Melding sendt")
else:
    print("Melding stoppet")