
from integracoes_api import consultar_cotacao

demandas = []


# CREATE - Cadastrar chamado
def cadastrar_chamado():
    print("\n--- CADASTRO DE CHAMADO ---")

    try:
        novo_id = int(input("Digite o ID do chamado: "))

        if novo_id <= 0:
            print("ERRO: O ID deve ser um número positivo!")
            return

    except ValueError:
        print("ERRO: Digite um ID numérico válido!")
        return

    # Verificar se o ID já existe
    for chamado_existente in demandas:
        if chamado_existente["id"] == novo_id:
            print("ERRO: Já existe um chamado com esse ID!")
            return

    titulo = input("Digite o título: ").strip()
    solicitante = input("Digite o nome do solicitante: ").strip()
    prioridade = input("Digite a prioridade: ").strip().lower()
    cep = input("Digite o CEP: ").strip()
    cidade = input("Digite a cidade: ").strip()
    status = input("Digite o status: ").strip()

    # Validar campos obrigatórios
    if (titulo == "" or solicitante == "" or prioridade == ""
            or cep == "" or cidade == "" or status == ""):
        print("ERRO: Preencha todos os campos!")
        return

    # Solicitar e validar valor estimado
    try:
        valor_estimado_brl = float(
            input("Digite o valor estimado em reais: R$ ")
            .replace(",", ".")
        )

        if valor_estimado_brl < 0:
            print("ERRO: O valor não pode ser negativo!")
            return

    except ValueError:
        print("ERRO: Digite um valor numérico válido!")
        return

    # Armazenar informações do chamado
    chamado = {
        "id": novo_id,
        "titulo": titulo,
        "solicitante": solicitante,
        "prioridade": prioridade,
        "valor_estimado_brl": valor_estimado_brl,
        "cep": cep,
        "cidade": cidade,
        "status": status
    }

    demandas.append(chamado)
    print("Chamado cadastrado com sucesso!")

    # Exibir conversão para dólar
    exibir_valor_em_dolar(chamado)


# FUNÇÃO - Converter e exibir valor em dólar
def exibir_valor_em_dolar(chamado):
    cotacao = consultar_cotacao()

    if cotacao is None:
        print("Conversão em dólar indisponível no momento.")
        return

    try:
        cotacao = float(cotacao)

        if cotacao <= 0:
            print("Cotação inválida. Não foi possível converter.")
            return

        valor_em_dolar = chamado["valor_estimado_brl"] / cotacao

        print(
            "Valor estimado em dólar: US$ {:.2f}".format(
                valor_em_dolar
            )
        )

    except (ValueError, TypeError):
        print("Não foi possível realizar a conversão.")


# FUNÇÃO - Exibir informações de um chamado
def exibir_chamado(chamado):
    print("------------------------")
    print("ID:", chamado["id"])
    print("Título:", chamado["titulo"])
    print("Solicitante:", chamado["solicitante"])
    print("Prioridade:", chamado["prioridade"])

    print("Valor estimado: R$ {:.2f}".format(
        chamado["valor_estimado_brl"]
    ))

    exibir_valor_em_dolar(chamado)

    print("CEP:", chamado["cep"])
    print("Cidade:", chamado["cidade"])
    print("Status:", chamado["status"])


# READ - Listar chamados
def listar_chamados():
    print("\n--- LISTA DE CHAMADOS ---")

    if len(demandas) == 0:
        print("Nenhum chamado cadastrado.")
        return

    for chamado in demandas:
        exibir_chamado(chamado)


# READ - Buscar chamado por ID
def buscar_chamado():
    print("\n--- BUSCAR CHAMADO ---")

    try:
        id_busca = int(input("Digite o ID do chamado: "))
    except ValueError:
        print("ERRO: Digite um ID numérico válido!")
        return

    for chamado in demandas:
        if chamado["id"] == id_busca:
            exibir_chamado(chamado)
            return

    print("Chamado não encontrado!")


# READ - Filtrar chamados por prioridade
def filtrar_por_prioridade():
    print("\n--- FILTRAR POR PRIORIDADE ---")

    prioridade_busca = input(
        "Digite a prioridade que deseja buscar: "
    ).strip().lower()

    encontrou = False

    for chamado in demandas:
        if chamado["prioridade"].strip().lower() == prioridade_busca:
            exibir_chamado(chamado)
            encontrou = True

    if not encontrou:
        print("Nenhum chamado encontrado com essa prioridade.")


# UPDATE - Atualizar status
def atualizar_status():
    print("\n--- ATUALIZAR STATUS ---")

    try:
        id_busca = int(input("Digite o ID do chamado: "))
    except ValueError:
        print("ERRO: Digite um ID numérico válido!")
        return

    for chamado in demandas:
        if chamado["id"] == id_busca:
            novo_status = input("Digite o novo status: ").strip()

            if novo_status == "":
                print("ERRO: O status não pode ficar vazio!")
                return

            chamado["status"] = novo_status
            print("Status atualizado com sucesso!")
            return

    print("Chamado não encontrado!")


# DELETE - Excluir chamado
def excluir_chamado():
    print("\n--- EXCLUIR CHAMADO ---")

    try:
        id_busca = int(input("Digite o ID do chamado: "))
    except ValueError:
        print("ERRO: Digite um ID numérico válido!")
        return

    for chamado in demandas:
        if chamado["id"] == id_busca:
            demandas.remove(chamado)
            print("Chamado excluído com sucesso!")
            return

    print("Chamado não encontrado!")


# MENU PRINCIPAL
def menu():
    while True:
        print("\n===== TECHFLOW CORE =====")
        print("1 - Cadastrar chamado")
        print("2 - Listar chamados")
        print("3 - Buscar chamado")
        print("4 - Atualizar status")
        print("5 - Excluir chamado")
        print("6 - Filtrar chamados por prioridade")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_chamado()

        elif opcao == "2":
            listar_chamados()

        elif opcao == "3":
            buscar_chamado()

        elif opcao == "4":
            atualizar_status()

        elif opcao == "5":
            excluir_chamado()

        elif opcao == "6":
            filtrar_por_prioridade()

        elif opcao == "0":
            print("Encerrando o TechFlow Core...")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    menu()
