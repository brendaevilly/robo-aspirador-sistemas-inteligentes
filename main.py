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
        while sala[x][y] != 0:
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

def conferir_sala(sala,linha,coluna, obstaculos,sujeira):
    contador_sujeira=0
    contador_obstaculos=0

    for lin in range(linha):
        for col in range(coluna):
            if sala[lin][col] == -1:
                contador_obstaculos += 1
            elif sala[lin][col]== 1:
                contador_sujeira += 1

    return contador_sujeira,contador_obstaculos


def plotar_robo(sala):
    x = random.randint(0, linhas-1)
    y = random.randint(0, colunas-1)
    while sala[x][y] == -1:
        x = random.randint(0, linhas-1)
        y = random.randint(0, colunas-1)
    sala[x][y] = 2

    return sala

sala = plotar_obstaculos_e_sujeiras(obstaculos, sujeira, sala)
contador_sujeira,contador_obstaculos = conferir_sala(sala,linhas,colunas,obstaculos,sujeira)
sala = plotar_robo(sala)

for linha in sala:
    print(linha)

print(f"Sujeiras: {contador_sujeira}")
print(f"Obstaculos: {contador_obstaculos}")




