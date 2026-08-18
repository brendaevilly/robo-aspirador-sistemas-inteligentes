import random
from plot_sala import plotar_sala

# define constantes
LIVRE = 0
OBSTACULO = -1
SUJEIRA = 1
ROBO = 2

# le e valida entradas
def le_dimensoes():
    while True:
        try:
            linhas = int(input("Linhas: "))
            colunas = int(input("Colunas: "))
            if linhas < 2 or colunas < 2:
                print("Use pelo menos 2 linhas e 2 colunas.")
                continue
            return linhas, colunas
        except ValueError:
            print("Digite um número inteiro válido.")

# seleciona randomicamente espaco livre na sala
def gera_posicao_livre_aleatoria(sala, linhas, colunas, ocupado=lambda v: v != LIVRE):
    x = random.randint(0, linhas - 1)
    y = random.randint(0, colunas - 1)
    while ocupado(sala[x][y]):
        x = random.randint(0, linhas - 1)
        y = random.randint(0, colunas - 1)
    return x, y

# coloca obstaculos e sujeiras na sala
def plotar_obstaculos_e_sujeiras(sala, linhas, colunas):
    qtd_obstaculos = int(linhas * colunas * 0.2)
    qtd_sujeira = int(linhas * colunas * 0.1)

    for _ in range(qtd_obstaculos):
        x, y = gera_posicao_livre_aleatoria(sala, linhas, colunas)
        sala[x][y] = OBSTACULO

    for _ in range(qtd_sujeira):
        x, y = gera_posicao_livre_aleatoria(sala, linhas, colunas)
        sala[x][y] = SUJEIRA

    return sala, qtd_obstaculos, qtd_sujeira

# conta os itens da sala para verificacoes futuras
def conferir_sala(sala,linha,coluna):
    contador_sujeira=0
    contador_obstaculos=0

    for lin in range(linha):
        for col in range(coluna):
            if sala[lin][col] == OBSTACULO:
                contador_obstaculos += 1
            elif sala[lin][col]== SUJEIRA:
                contador_sujeira += 1

    return contador_sujeira, contador_obstaculos

# coloca robo na sala, pode por me espaço livre ou em cima da sujeira
def posicionar_robo(sala, linhas, colunas):
    x, y = gera_posicao_livre_aleatoria(sala, linhas, colunas, ocupado=lambda v: v == OBSTACULO)
    sala[x][y] = ROBO
    return sala

if __name__ == "__main__":
    linhas, colunas = le_dimensoes()

    sala = [[LIVRE for _ in range(colunas)] for _ in range(linhas)]
    sala, qtd_obstaculos, qtd_sujeira = plotar_obstaculos_e_sujeiras(sala, linhas, colunas)
    sala = posicionar_robo(sala, linhas, colunas)

    contador_sujeira, contador_obstaculos = conferir_sala(sala, linhas, colunas)

    print(f"Sujeiras: {contador_sujeira}")
    print(f"Obstaculos: {contador_obstaculos}")

    caminho = plotar_sala(sala, linhas, colunas)
    print(f"Imagem salva em: {caminho}")




