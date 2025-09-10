# Exercício Intermediário 3 - Leitor de nomes em maiúsculo
nomes = ["Ana", "Bruno", "Carla", "Diego"]
with open("nomes.txt", "w", encoding="utf-8") as f:
    for n in nomes:
        f.write(n + "\n")

with open("nomes.txt", "r", encoding="utf-8") as f:
    for linha in f:
        print(linha.strip().upper())