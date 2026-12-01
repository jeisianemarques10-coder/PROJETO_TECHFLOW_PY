
# TECHFLOW CORE - PLANO DE TESTES

## Etapa 12 - Sprint 2: Testes e Versão Beta

### 1. Objetivo

Verificar o funcionamento das principais funcionalidades do sistema TechFlow Core, identificando possíveis erros e garantindo que as operações sejam executadas conforme os requisitos definidos.

### 2. Cenários de teste

| ID | Cenário | Entrada | Resultado esperado |
|----|---------|---------|---------------------|
| T01 | Cadastro válido | Informar todos os dados corretamente | Chamado cadastrado com sucesso |
| T02 | ID duplicado | Informar um ID já existente | Sistema impede o cadastro |
| T03 | Campos vazios | Deixar um ou mais campos obrigatórios vazios | Sistema informa que os campos devem ser preenchidos |
| T04 | Listagem | Selecionar a opção de listar chamados | Sistema apresenta os chamados cadastrados |
| T05 | Busca | Informar um ID existente | Sistema apresenta os dados do chamado |
| T06 | Atualização | Informar um ID existente e um novo status | Sistema atualiza o status |
| T07 | Exclusão | Informar o ID de um chamado existente | Sistema exclui o chamado |
| T08 | Filtro por prioridade | Informar uma prioridade cadastrada | Sistema apresenta apenas os chamados daquela prioridade |

### 3. Registro dos resultados

Os resultados de cada cenário serão registrados após a execução dos testes, indicando se o comportamento observado correspondeu ao resultado esperado.

### 4. Observações

A conversão de valores de reais para dólares utiliza a AwesomeAPI. A funcionalidade está implementada, porém sua validação depende do acesso à internet, que apresenta limitações no ambiente do SENAI.

### 5. Resultados dos testes

| ID | Resultado | Observação |
|---|---|---|
| T01 | Aprovado | Cadastro realizado corretamente. Consulta à cotação indisponível devido à conexão com a internet. |

| T02 | Aprovado | Sistema identificou o ID duplicado e impediu o cadastro. |

| T03 | Aprovado | Sistema identificou o campo obrigatório vazio e impediu o cadastro. |

| T04 | Aprovado | Chamado listado corretamente, com seus dados e valor em reais. |

| T05 | Aprovado | Sistema localizou o chamado pelo ID e exibiu suas informações corretamente. |

| T06 | Aprovado | Status do chamado atualizado com sucesso para "em andamento". |

| T07 | Aprovado | Chamado excluído com sucesso pelo ID informado. |

| T08 | Aprovado | Filtro exibiu somente o chamado com prioridade alta, conforme solicitado. |