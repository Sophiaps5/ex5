nome = input("Nome:")
idade = input("Idade:")
with open("dados.txt", "w") as arq:
    arq.write(Nome + "\n")
        arq.write(Idade + "\n")
        with open("dados.txt", "r") as arq:
print(arq.read())
