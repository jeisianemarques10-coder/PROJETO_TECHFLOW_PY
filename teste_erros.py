
while True:
    try:
        idade = int(input("Digite sua idade: "))
        print("Idade:", idade)
        break

    except ValueError:
        print("Erro: digite apenas números.")

    finally:
        print("Operação finalizada.")
