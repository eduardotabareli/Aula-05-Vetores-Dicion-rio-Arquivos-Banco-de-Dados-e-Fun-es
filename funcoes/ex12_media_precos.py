import json
def media_precos_produtos():
    with open("produtos_exportados.json","r",encoding="utf-8") as f:
        dados = json.load(f)
    return sum(p["preco"] for p in dados)/len(dados)