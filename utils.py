
import os


def validar_texto(texto):
    """Verifica se o texto está preenchido."""
    if texto.strip() == "":
        return False
    return True


def padronizar_prioridade(prioridade):
    """Padroniza a escrita da prioridade."""
    return prioridade.strip().lower()


def limpar_tela():
    """Limpa o terminal conforme o sistema operacional."""
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def exibir_cabecalho(titulo):
    """Exibe um cabeçalho organizado no terminal."""
    print("\n" + "=" * 40)
    print(titulo.center(40))
    print("=" * 40)


def formatar_cep(cep):
    """Padroniza o CEP no formato 00000-000."""
    cep = "".join(caractere for caractere in cep if caractere.isdigit())

    if len(cep) == 8:
        return cep[:5] + "-" + cep[5:]

    return cep

