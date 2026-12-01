prioridade_chamado = input("Prioridade do chamado: ")
prazo_em_dias = int(input("Prazo em dias: "))
pontos_prioridade = 0

if prioridade_chamado == "alta":
    pontos_prioridade = 3
elif prioridade_chamado == "media":
    pontos_prioridade = 2
elif prioridade_chamado == "baixa":
    pontos_prioridade = 1
else:
    pontos_prioridade = 0

PRAZO_URGENTE = 2
PRAZO_PROXIMO = 5

if prazo_em_dias <= PRAZO_URGENTE:
    situacao_prazo = "URGENTE"
elif prazo_em_dias <= PRAZO_PROXIMO:
    situacao_prazo = "PROXIMO DO PRAZO"
else:
    situacao_prazo  = "DENTRO DO PRAZO"

print("PONTOS:", pontos_prioridade)
print("SITUACAO:", situacao_prazo)