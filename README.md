# Avaliação de Desempenho e Otimização de Código com Locust

Este repositório contém o projeto prático de medição, relato e otimização do desempenho básico de uma API REST monolítica usando a ferramenta Locust. O objetivo principal foi identificar um gargalo de processamento síncrono, aplicar técnicas de refatoração de código e comparar o comportamento do sistema nos cenários antes (Baseline) e depois (Otimizado).

## Tecnologias Utilizadas
* **Linguagem:** Python
* **Framework API:** FastAPI (Uvicorn)
* **Ferramenta de Testes:** Locust

## Mix de Carga (Workload Mix)
O plano de teste simulou usuários reais distribuídos entre quatro endpoints diferentes seguindo as proporções exigidas:
* `GET /api/recurso-lento` — **40%** dos acessos (Rota com gargalo)
* `GET /api/recurso-detalhe/{id}` — **30%** dos acessos (Consulta simples)
* `GET /api/status` — **20%** dos acessos (Healthcheck leve)
* `POST /api/recurso` — **10%** dos acessos (Cadastro simples)

## Como Reproduzir os Testes

### 1. Pré-requisitos
Certifique-se de ter o Python instalado em sua máquina. Instale as dependências executando o comando abaixo no terminal do projeto:

`pip install fastapi uvicorn locust`

### 2. Executando a API
Para iniciar o servidor local da API, execute:

`uvicorn main:app --reload`

A API estará acessível em http://127.0.0.1:8000.

### 3. Executando o Locust
Em um segundo terminal (na mesma pasta), inicie o Locust:

`locust`

Abra o seu navegador e acesse a interface gráfica em http://localhost:8089.

### 4. Configuração do Cenário de Carga
Para replicar os experimentos realizados:

Number of users: 50
Spawn rate: 5
Host: http://127.0.0.1:8000


📁 Estrutura de Pastas do Repositório:

main.py: Código-fonte da API contendo os endpoints propostos.

locustfile.py: Script de teste contendo as tarefas e a distribuição de pesos.

results/: Pasta com os relatórios CSV extraídos diretamente do Locust e a tabela consolidada de resultados.