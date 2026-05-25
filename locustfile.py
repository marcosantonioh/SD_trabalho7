from locust import HttpUser, task, between

class APIUser(HttpUser):
    # Simula o tempo que um usuário "real" demora pensando entre um clique e outro
    wait_time = between(0.5, 1.5)

    @task(40)  # Representa os 40% de peso exigidos
    def rota_lenta(self):
        self.client.get("/api/recurso-lento", name="/api/recurso-lento")

    @task(30)  # 30% de peso
    def rota_detalhe(self):
        # Passando o ID 1 que já deixamos cadastrado na memória da API
        self.client.get("/api/recurso-detalhe/1", name="/api/recurso-detalhe/{id}")

    @task(20)  # 20% de peso
    def rota_status(self):
        self.client.get("/api/status", name="/api/status")

    @task(10)  # 10% de peso
    def rota_cadastro(self):
        self.client.post("/api/recurso", json={"nome": "Novo Item Teste"}, name="/api/recurso")