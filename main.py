# Projeto: Consulta de clima com WeatherAPI
# Descrição : Faz uma requisição a API do WeatherAPI e exibe a temperatura atual e a descrição do clima de uma cidade específica.

# importando as bibliotecas necessárias

# request serve para trabalhar com APIs e fazer requisições
import requests

import os

# função para carregar as variáveis do arquivo .env
from dotenv import load_dotenv

# lê o arquivo .env e carrega as variáveis como variáveis de ambiente
load_dotenv()

# busca o valor da variável "API_KEY" que esta escondida e protegida no .env
api_key = os.getenv("api_key")

# pprint serve para imprimir textos de forma mais legível e organizada no terminal
import pprint

# minha chave pessoal da API, cada usuário tem a sua

# link da API no formato JSON
link_api = "http://api.weatherapi.com/v1/current.json"

# dicionário com parametros que serão enviados na requisição
# key: chave de autenticação
# q: cidade que será consultada
# lang: idioma da resposta
parametros = {
    "key": api_key,
    "q": "São Paulo",
    "lang": "pt"
}

# faz uma requisição GET ao endpoint, passando os parametros
# o requests monta automaticamente a URL com os params
resposta = requests.get(link_api, params=parametros)

# verifica se a requisição foi bem sucedida (status 200)
if resposta.status_code == 200:

    # converte a resposta de JSON para um dicionário Python
    dados_requisicao = resposta.json()

    # acessa a temperatura atual dentro do dicionario
    # estutrura: dados_requisicao -> "current" -> "temp_c"
    temp = dados_requisicao["current"]["temp_c"]

    # acessa a descrição textual do clima (ex.: ensolarado)
    descricao = dados_requisicao["current"]["condition"]["text"]

    # exibe os dados no terminal
    print(temp)
    print(descricao)
