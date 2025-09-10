# Exercício Avançado 1 - Usuário em JSON
import json
usuario = {"nome": "Carlos", "idade": 28, "cidade": "Curitiba"}
with open("usuario.json", "w", encoding="utf-8") as f:
    json.dump(usuario, f, ensure_ascii=False, indent=4)