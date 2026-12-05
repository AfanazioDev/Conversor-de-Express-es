textSpeakDictionary = {
    "rs": "risos",
    "tmb": "também",
    "vc": "você",
    "pq": "porque"
}

def addDictionaryItem():
    txtToAdd = input("Insira a expressão a ser adicionada ao dicionário: ").strip().lower()

    if not txtToAdd:
        print("Erro: você precisa digitar uma expressão!")

    elif txtToAdd in textSpeakDictionary:
        print("Essa expressão já existe no dicionário!")

    else:
        meaning = input("O que ela significa? ").strip()

        if meaning:
            textSpeakDictionary[txtToAdd] = meaning
            print("Expressão adicionada com sucesso!")
        else:
            print("Erro: você precisa informar o significado!")


addDictionaryItem()

print("\nDicionário atualizado:")
print(textSpeakDictionary)
