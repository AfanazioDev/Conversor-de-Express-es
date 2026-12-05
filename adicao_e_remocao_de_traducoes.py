

def displayMenu():
    print("\nCONVERSOR DE EXPRESSÕES")
    print("-" * 30)
    print("c = converter uma frase")
    print("p = imprimir dicionário")
    print("a = adicionar uma palavra")
    print("d = remover uma palavra")
    print("q = sair")
    print("-" * 30)


def convertSentence():
    sentence = input("Insira uma frase para traduzir: ").lower()
    translatedSentence = ""

    words = sentence.split()

    for word in words:
        if word in textSpeakDictionary:
            translatedSentence += textSpeakDictionary[word] + " "
        else:
            translatedSentence += word + " "

    print("==>")
    print(translatedSentence)


def addDictionaryItem():
    itemToAdd = input("Insira a expressão: ").lower()

    if itemToAdd not in textSpeakDictionary:
        meaning = input("O que ela significa? ")
        textSpeakDictionary[itemToAdd] = meaning
        print("Expressão adicionada com sucesso!")
    else:
        print("Essa expressão já existe!")


def deleteDictionaryItem():
    itemToDelete = input("Insira a expressão a remover: ").lower()

    if itemToDelete in textSpeakDictionary:
        del textSpeakDictionary[itemToDelete]
        print("Expressão removida com sucesso!")
    else:
        print("Essa expressão não está no dicionário!")


# Dicionário inicial
textSpeakDictionary = {
    "rs": "risos",
    "tmb": "também",
    "vc": "você",
    "pq": "porque"
}

running = True

while running:
    displayMenu()

    menuChoice = input("Escolha uma opção: ").lower()

    if menuChoice == "c":
        convertSentence()

    elif menuChoice == "p":
        print("\nDicionário:")
        print(textSpeakDictionary)

    elif menuChoice == "a":
        addDictionaryItem()

    elif menuChoice == "d":
        deleteDictionaryItem()

    elif menuChoice == "q":
        running = False
        print("Programa encerrado!")

    else:
        print("Escolha inválida!")
