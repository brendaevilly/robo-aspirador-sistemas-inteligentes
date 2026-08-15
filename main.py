import random

linhas = int(input("Linhas: "))
colunas = int(input("Colunas: "))

obstaculos = (linhas*colunas)*0.2
sujeira = (linhas*colunas)*0.1

sala = [[0 for _ in range(colunas)] for _ in range(linhas)]

def plotar_obstaculos_e_sujeiras(obstaculos, sujeira, sala):
    
    for _ in range(int(obstaculos)):
        x = random.randint(0, linhas-1)
        y = random.randint(0, colunas-1)
        sala[x][y] = -1

    for _ in range(int(sujeira)):
        x = random.randint(0, linhas-1)
        y = random.randint(0, colunas-1)
        while sala[x][y] != 0:
            x = random.randint(0, linhas-1)
            y = random.randint(0, colunas-1)

        sala[x][y] = 1

    return sala

sala = plotar_obstaculos_e_sujeiras(obstaculos, sujeira, sala)

for linha in sala:
    print(linha)




