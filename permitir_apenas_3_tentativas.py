passwordDictionary = {
    "programador": "acesso"
}

loginAttempts = 0

while loginAttempts < 3:

    print("\nPROGRAMA SUPER SECRETO")
    print("=" * 30)

    name = input("Nome: ").lower()
    password = input("Senha: ")

    if name in passwordDictionary and password == passwordDictionary[name]:

        print("\nBEM-VINDO", name.upper())
        break

    else:
        loginAttempts += 1

        print("\nNome ou senha incorretos!")
        print("Tentativas restantes:", 3 - loginAttempts)

if loginAttempts == 3:
    print("\nACESSO BLOQUEADO!")

