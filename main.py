import random
from plot_sala import plotar_sala

LIVRE = 0
OBSTACULO = -1
SUJEIRA = 1
ROBO = 2
VISITADA = 3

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

def gera_posicao_livre_aleatoria(sala, linhas, colunas, ocupado=lambda v: v != LIVRE):
    x = random.randint(0, linhas - 1)
    y = random.randint(0, colunas - 1)

    while ocupado(sala[x][y]):
        x = random.randint(0, linhas - 1)
        y = random.randint(0, colunas - 1)

    return x, y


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


def posicionar_robo(sala, linhas, colunas):
    x, y = gera_posicao_livre_aleatoria(sala, linhas, colunas, ocupado=lambda v: v == OBSTACULO)
    sala[x][y] = ROBO

    return sala, x, y

def sensor(sala, posicao_real, direcao):
    linha, coluna = posicao_real

    movimentos = {
        "cima": (-1, 0), 
        "baixo": (1, 0),
        "esquerda": (0, -1),
        "direita": (0, 1)
    }

    dl, dc = movimentos[direcao]
    nova_linha = linha + dl
    nova_coluna = coluna + dc

    if nova_linha < 0 or nova_coluna < 0:
        return OBSTACULO

    try:
        return sala[nova_linha][nova_coluna]
    except IndexError:
        return OBSTACULO

def limpar(sala, posicao_real):
    linha, coluna = posicao_real

    if sala[linha][coluna] == SUJEIRA:
        sala[linha][coluna] = LIVRE
        print(f"Robô limpou sujeira em " f"{posicao_real}")

        return True
    return False

def mover_robo(sala, posicao_real, direcao, visitadas_reais):
    linha, coluna = posicao_real

    movimentos = {
        "cima": (-1, 0),
        "baixo": (1, 0),
        "esquerda": (0, -1),
        "direita": (0, 1)
    }

    dl, dc = movimentos[direcao]
    nova_linha = linha + dl
    nova_coluna = coluna + dc

    if nova_linha < 0 or nova_coluna < 0:
        return None

    try:
        conteudo = sala[nova_linha][nova_coluna]
    except IndexError:
        return None

    if conteudo == OBSTACULO:
        return None

    sala[linha][coluna] = VISITADA
    sala[nova_linha][nova_coluna] = ROBO
    visitadas_reais.add((nova_linha, nova_coluna))

    return nova_linha, nova_coluna

def mostrar_sala(sala, linhas, colunas):
    plotar_sala(sala, linhas, colunas, caminho_saida="sala.png")

def andar(sala, linhas, colunas, posicao_real, posicao_robo, visitadas, caminho, visitadas_reais):
    visitadas.add(posicao_robo)
    caminho.append(posicao_robo)

    limpar(sala, posicao_real)
    mostrar_sala(sala, linhas, colunas)

    direcoes = [
        ("cima", (-1, 0)),
        ("direita", (0, 1)),
        ("baixo", (1, 0)),
        ("esquerda", (0, -1))
    ]

    for direcao, (dl, dc) in direcoes:
        nova_posicao_robo = (posicao_robo[0] + dl, posicao_robo[1] + dc)

        if nova_posicao_robo in visitadas:
            continue
        conteudo = sensor(sala, posicao_real, direcao)
        if conteudo == OBSTACULO:
            continue

        nova_posicao_real = mover_robo(sala, posicao_real, direcao, visitadas_reais)
        if nova_posicao_real is None:
            continue

        print(f"Robô se moveu para " f"{nova_posicao_robo}")
        mostrar_sala(sala, linhas, colunas)

        andar(sala, linhas, colunas, nova_posicao_real, nova_posicao_robo, visitadas, caminho, visitadas_reais)

        direcoes_inversas = {
            "cima": "baixo",
            "baixo": "cima",
            "esquerda": "direita",
            "direita": "esquerda"
        }

        direcao_inversa = direcoes_inversas[direcao]
        posicao_real_volta = mover_robo(sala, nova_posicao_real, direcao_inversa, visitadas_reais)
        print(f"Robô retornou para " f"{posicao_robo}")

        mostrar_sala(sala, linhas, colunas)
        posicao_real = posicao_real_volta

if __name__ == "__main__":
    linhas, colunas = le_dimensoes()
    sala = [[LIVRE for _ in range(colunas)] for _ in range(linhas)]
    sala, qtd_obstaculos, qtd_sujeira = plotar_obstaculos_e_sujeiras(sala, linhas, colunas)

    sala, x, y = posicionar_robo(sala, linhas, colunas)
    posicao_real = (x, y)
    posicao_robo = (0, 0)

    visitadas = set()
    caminho = []
    visitadas_reais = {posicao_real}
    mostrar_sala(sala, linhas, colunas)

    andar(sala, linhas, colunas, posicao_real, posicao_robo, visitadas, caminho, visitadas_reais)

    print("\nCaminho percorrido pelo robô:")
    print(caminho)
    print("\nPosições conhecidas pelo robô:")
    print(visitadas)