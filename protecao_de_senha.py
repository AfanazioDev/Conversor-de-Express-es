passwordDictionary = {
    "programador": "acesso"
}

print("Programa super secreto")
print("=" * 30)

name = input("Nome: ").lower()
password = input("Senha: ")

if name in passwordDictionary and password == passwordDictionary[name]:
    print("\nBEM-VINDO", name.upper())
else:
    print("\nNome ou senha incorretos!")

