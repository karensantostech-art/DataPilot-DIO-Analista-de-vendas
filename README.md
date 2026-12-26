# DataPilot - LLM Analista de Vendas
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)

## Visão Geral e Origem dos Dados

### O que o DataPilot faz
O DataPilot analisa uma planilha de vendas, calcula as métricas de negócio definidas,
exibe um gráfico com os resultados da análise e permite o filtro por categoria, 
além de interação via chatbot,
onde o usuário pode fazer perguntas sobre os dados da planilha. Foram
utilizados modelos gratuitamente disponibilizados pelo OpenRouter.

### Origem e estrutura dos dados de vendas
Os dados brutos se encontram na pasta `data` no arquivo `sales.csv`, e incluem o registro de 30 pedidos 
realizados, com os seguintes atributos: `pedido_id`, `data`, `produto`, `categoria`, `cliente_id`, `cidade`,
`canal`, `quantidade`, `preco_unitario` e `status`. Esse arquivo é reorganizado e padronizado por meio do código presente no
arquivo `preprocess.py` e essa versão é salva na pasta `data_processed` no arquivo `data_processed.csv`.

### Pipeline de pré-processamento e cálculo de métricas
O arquivo de pré-processamento envolve inicialmente a base de dados padronizada 
e reorganizada como dito no tópico anterior,
seguida pela formatação das datas, a criação da coluna `mes`, a padronização dos nomes das colunas,
cópias de registros são apagados (evitando a redundância), criação da coluna 
`receita(quantidade * preco_unitario)` e
a criação do novo arquivo formatado na pasta `data_processed`.

Em seguida, o módulo de métricas calcula os indicadores de vendas 
— como receita total, total de pedidos, produtos vendidos, clientes únicos, 
ticket médio, taxa de cancelamento, 
receita por mês e desempenho por produto 
— aplicando as regras de filtro por status

## Demonstração em Funcionamento
* Print do painel interativo (KPIs, filtros e gráfico)

![Painel interativo do DataPilot - Parte 1](prints/painel_interativo_parte_1.png)


![Painel interativo do DataPilot - Parte 2](prints/painel_interativo_parte_2.png)
  
* Print de uma conversa respondida no chat com os dados

![Chat do DataPilot respondendo pergunta sobre vendas](prints/conversa_llm.png)

### Pré-requisitos e criação/ativação do ambiente virtual
- Python 3 instalado;
- Git (opcional, para clonar o repositório);
- Biblioteca Pandas;
- Biblioteca Streamlit;
- Biblioteca OpenRouter;
- Biblioteca Plotly;
- Biblioteca Dotenv;
- Chave API do OpenRouter.

Primeiro abra o terminal da sua máquina (Prompt de Comando, PowerShell ou Terminal do Linux/Mac). 
Clone o repositório com o comando:

**Via Git:**

```bash
git clone https://github.com/karensantostech-art/DataPilot-DIO-Analista-de-vendas.git
cd DataPilot-DIO-Analista-de-vendas
```

Caso não tenha o git instalado, baixe o arquivo ZIP diretamente pelo botão verde 
**Code > Download ZIP** no GitHub e descompacte a pasta no seu computador.

### Instalação das dependências do projeto

Algumas das bibliotecas utilizadas no projeto são nativas do Python, como é o caso de:

- json
- decimal
- os

A seguir os comandos de terminal para a instalação das bibliotecas:

```bash
  pip install pandas streamlit openrouter plotly python-dotenv
```

###  Configuração do arquivo `.env`
O arquivo `.env` contém as variáveis de ambiente utilizadas no projeto para realizar o
funcionamento do chatbot. As variáveis de ambiente são a chave API do OpenRouter (para obtê-la
é preciso fazer login no [site OpenRouter](https://openrouter.ai/openrouter/free) 
e criar sua chave API), e o modelo de IA escolhido (que pode ser escolhido na [seção de modelos de
IA no OpenRouter](https://openrouter.ai/collections/free-models)). Assim, copie a estrutura
presente no `.env.example`, crie o arquivo `.env` e cole nele a estrutura e substitua pelos
valores reais.


### Execução do pré-processamento de dados
Para executar o pré-processamento dos dados, abra o terminal, e na pasta do projeto, mova
para a pasta `src` e execute:

```bash
    cd src
    python preprocess.py
```

### Inicialização da aplicação com Streamlit
Para inicializar o projeto basta abrir o terminal, vá até a pasta do seu projeto 
e execute o seguinte comando:

```bash
  streamlit run app.py
```

### Melhoria escolhida (motivação e como foi aplicada no projeto)

A melhoria escolhida foi `desempenho_por_produto` que recebe o arquivo,
filtra os pedidos válidos e retorna a receita gerada por cada produto e a
quantidade vendida de cada um. Sendo exibidos do mais vendido ao menos vendido.
Assim, o chatbot pode responder perguntas sobre desempenho individual de cada produto.

## Estrutura do Projeto

```text
DataPilotDio/
├── data/
│   └── sales.csv           # Dados brutos de vendas
├── data_processed/
│   └── data_processed.csv  # Dados tratados e padronizados
├── prints/ # Prints do funcionamento do projeto
│   ├── conversa_llm.png
│   ├── painel_interativo_parte_1.png
│   ├── painel_interativo_parte_2.png
├── src/
│   ├── __init__.py         # Torna a pasta src um pacote Python
│   ├── llm.py              # Integração com a API do OpenRouter e prompts
│   ├── metrics.py          # Funções de cálculo das métricas de vendas
│   └── preprocess.py       # Script de limpeza e pré-processamento dos dados
├── .env.example            # Modelo de configuração das variáveis de ambiente
└── app.py                  # Interface web em Streamlit (painel e chatbot)
````

## Observações

Este é um projeto educacional desenvolvido no contexto de o 
bootcamp da DIO de Santander - Dados com Python e IA.

