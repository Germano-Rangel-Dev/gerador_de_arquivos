def gerar_dados():
    quantidade = int(input("Quantos registros deseja criar? "))

    with open("dados.txt", "w") as f:
        for i in range(quantidade):
            print(f"\nRegistro {i+1}")
            nome = input("Nome: ")
            email = input("Email: ")

            f.write(f"{nome} - {email}\n")

    print("Arquivo gerado com sucesso!")

if __name__ == "__main__":
    gerar_dados()