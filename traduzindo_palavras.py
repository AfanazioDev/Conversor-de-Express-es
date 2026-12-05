textSpeakDictionary = {
    "rs": "risos",
    "tmb": "também"
}

print("Dicionário =", textSpeakDictionary)

print("\nrs =", textSpeakDictionary["rs"])

key = input("\nO que você gostaria de converter? ")

if key in textSpeakDictionary:
    print(key, "=", textSpeakDictionary[key])
else:
    print("Expressão não encontrada!")
