txtToAdd = input("Insira a expressão a ser adicionada ao dicionário: ").lower()

if txtToAdd not in textSpeakDictionary:
    meaning = input("O que ela significa? ")

    textSpeakDictionary[txtToAdd] = meaning

    print("Expressão adicionada com sucesso!")
else:
    print("Essa expressão já existe no dicionário!")
