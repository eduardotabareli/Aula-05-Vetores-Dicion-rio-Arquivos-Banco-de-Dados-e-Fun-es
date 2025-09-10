import json
def exportar_produtos(produtos):
    with open("produtos_exportados.json","w",encoding="utf-8") as f:
        json.dump(produtos,f,ensure_ascii=False,indent=4)