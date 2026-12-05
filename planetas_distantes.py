planetDictionary = {
    "mercúrio": 91700000
}

planet = input("Digite um planeta: ").lower()

if planet in planetDictionary:
    print(
        planet,
        "está a",
        planetDictionary[planet],
        "km da Terra"
    )
else:
    print("Planeta não encontrado!")
