

import urllib.request
import urllib.error
import json


def consultar_cep(cep):
    """Consulta um CEP utilizando a API ViaCEP."""
    try:
        url = f"https://viacep.com.br/ws/{cep}/json/"

        resposta = urllib.request.urlopen(url, timeout=10)
        dados = json.loads(resposta.read())

        if "erro" in dados:
            print("CEP não encontrado.")
            return None

        return dados

    except urllib.error.URLError:
        print(
            "Não foi possível consultar o CEP. "
            "Verifique sua conexão com a internet."
        )
        return None

    except json.JSONDecodeError:
        print("Não foi possível interpretar os dados do CEP.")
        return None


def consultar_cotacao():
    """Consulta a cotação atual do dólar pela AwesomeAPI."""
    try:
        url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"

        resposta = urllib.request.urlopen(url, timeout=10)
        dados = json.loads(resposta.read())

        return dados["USDBRL"]["bid"]

    except urllib.error.URLError:
        print(
            "Não foi possível consultar a cotação. "
            "Verifique sua conexão com a internet."
        )
        return None

    except (KeyError, json.JSONDecodeError):
        print("Não foi possível interpretar os dados da cotação.")
        return None

    if __name__ == "__main__":
        cotacao = consultar_cotacao()
        print("Cotação recebida:", cotacao)
