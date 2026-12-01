

# PROJETO TECHFLOW CORE

import gerenciador_demandas
import utils
import integracoes_api


def executar_sistema():
    """Inicia o sistema TechFlow Core."""
    utils.limpar_tela()
    utils.exibir_cabecalho("TECHFLOW CORE")
    gerenciador_demandas.menu()


if __name__ == "__main__":
    executar_sistema()
