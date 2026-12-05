textSpeakDictionary = {
    "rs": "risos",
    "tmb": "também",
    "vc": "você",
    "pq": "porque"
}

sentence = input("Insira uma frase para traduzir: ").lower()

wordsToTranslate = sentence.split()

translatedSentence = ""

for word in wordsToTranslate:

    if word in textSpeakDictionary:
        translatedSentence += textSpeakDictionary[word] + " "
    else:
        translatedSentence += word + " "

print("==>")
print(translatedSentence)
