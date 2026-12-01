from utils import (
    validar_texto,
    padronizar_prioridade,
    limpar_tela,
    exibir_cabecalho,
    formatar_cep
)

print("Texto válido:", validar_texto("TechFlow"))
print("Texto vazio:", validar_texto("   "))

print("Prioridade:", padronizar_prioridade(" ALTA "))

print("CEP formatado:", formatar_cep("55123456"))

exibir_cabecalho("TECHFLOW CORE")

input("Pressione ENTER para limpar a tela...")
limpar_tela()

