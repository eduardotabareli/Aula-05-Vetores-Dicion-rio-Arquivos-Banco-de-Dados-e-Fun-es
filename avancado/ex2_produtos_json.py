# Exercício Avançado 2 - Produtos em JSON
import json
produtos = [
    {"nome": "Teclado", "preco": 150.0, "quantidade": 10},
    {"nome": "Mouse", "preco": 80.0, "quantidade": 25},
    {"nome": "Monitor", "preco": 700.0, "quantidade": 5},
]
with open("produtos.json", "w", encoding="utf-8") as f:
    json.dump(produtos, f, ensure_ascii=False, indent=4)