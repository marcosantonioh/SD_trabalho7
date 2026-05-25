from fastapi import FastAPI
from pydantic import BaseModel
import time

app = FastAPI(title="API Monolítica para Teste de Carga")

# Banco de dados simulado na memória do sistema
banco_simulado = {
    1: {"id": 1, "nome": "Item Otimizado 1", "status": "ativo"},
    2: {"id": 2, "nome": "Item Otimizado 2", "status": "ativo"}
}

# Modelo de dados para o endpoint de POST
class Item(BaseModel):
    nome: str

# 1. Rota Leve: Status Check (20% dos acessos)
@app.get("/api/status")
def get_status():
    return {"status": "ok", "integridade": "100%"}

# 2. Rota Simples: Detalhe por ID (30% dos acessos)
@app.get("/api/recurso-detalhe/{item_id}")
def get_detalhe(item_id: int):
    # Retorna o item se existir, ou um padrão caso não encontre
    item = banco_simulado.get(item_id, {"id": item_id, "nome": "Item Genérico", "status": "ativo"})
    return item

# 3. Rota Simples: Cadastro de Novos Dados (10% dos acessos)
@app.post("/api/recurso")
def cadastrar_recurso(item: Item):
    novo_id = len(banco_simulado) + 1
    banco_simulado[novo_id] = {"id": novo_id, "nome": item.nome, "status": "ativo"}
    return {"mensagem": "Recurso cadastrado com sucesso", "id": novo_id}

# 4. ROTA LENTA: O Gargalo de Código (40% dos acessos)
@app.get("/api/recurso-lento")
def get_recurso_lento():
    
    # resultado_inutil = 0
    
    # for i in range(10_000_000):  
    #     resultado_inutil += i % 2

    # return {
    #     "mensagem": "Busca pesada concluída",
    #     "linhas_processadas": 10000000,
    #     "resultado": resultado_inutil
    # }



    # VERSÃO OTIMIZADA
    
    resultado_otimizado = 5000000
    
    return {
        "mensagem": "Busca otimizada (Cache/Algoritmo O(1))",
        "linhas_processadas": 10000000,
        "resultado": resultado_otimizado
    }