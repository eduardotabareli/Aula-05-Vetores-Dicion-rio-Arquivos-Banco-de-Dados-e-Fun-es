# Exercício Avançado 3 - Ler produtos do JSON
import json
with open("produtos.json", "r", encoding="utf-8") as f:
    dados = json.load(f)
for p in dados:
    print(p["nome"], "-", p["preco"])