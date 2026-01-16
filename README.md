# Como executar o código
## Estrutura do Projeto

```bash

src
├── agent.py         # Configuração do agente e conexão com LLM
├── app.py           # Interface do usuário (Streamlit)
└── tools.py         # Definição das ferramentas
requirements.txt # Dependências do projeto
```

## Setup

### Instalação
Windows:
```bash
python -m venv venv
.\venv\Scripts\activate
```

Linux/MacOS:
```bash
python3 -m venv venv
source venv/bin/activate
```

### Dependências
```bash
pip install -r requirements.txt
```

## Configuração
Crie um arquivo `.env` na raiz do projeto com o seguinte conteúdo:
```env
OPENROUTER_API_KEY="sua_chave_aqui"
```

Caso o modelo padrão não seja desejado ou não esteja mais disponível, adicione a variável abaixo:
Obs: o modelo precisa suportar tool calling.
```env
OPENROUTER_MODEL_NAME="modelo_desejado"
```

## Execução
```bash
streamlit run src/app.py
```

# Lógica de Implementação

## Stack

* [Streamlit](https://streamlit.io/) - Interface Frontend.
* [LangChain](https://www.langchain.com/) & [LangGraph](https://langchain-ai.github.io/langgraph/) - Orquestração do Agente e gerenciamento de estado.
* [OpenRouter](https://openrouter.ai/) - API Gateway para acesso a LLMs.
    * *Modelo atual:* `google/gemma-3-27b-it:free`

## Lógica
O agente é configurado através do prompt para responder a perguntas gerais e utilizar uma ferramenta de cálculo quando necessário. A decisão entre chamar ou não a tool da calculadora é feita pelo LLM com base na pergunta do usuário. 

A tool da calculadora é implementada como uma função python e integrada ao agente através do LangGraph, implementada com lógica simples para avaliar as expressões fornecidas pelo agente.

Foi implementada uma interface visual simples usando streamlit para facilitar a usabilidade do usuário final.

# Aprendizados e pontos de melhoria

A integração entre o LangChain e o LLM via OpenRouter foi tranquila, a biblioteca e a comunidade do framework é bem ativa e com boa documentação.

Como pontos de melhoria, tenho alguns que faria com mais tempo:
- A calculadora poderia ser mais robusta e receber expressões mais complexas. Atualmente 15 + 12 + 10 levaria a duas chamadas de ferramenta (primeiro ele calcula 15 + 12, depois adiciona 10). O que implica em mais latência e custo. Uma possível solução seria integrar uma biblioteca de álgebra computacional para lidar com expressões mais complexas.

- A interface do usuário poderia ser mais elaborada. Além disso, a chamada de Tool poderia exibir os parâmetros que foram enviados para a tool, facilitando a observabilidade do agente pelo usuário final.
