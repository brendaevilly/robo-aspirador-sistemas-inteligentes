import random
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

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


def plotar_sala(sala, linhas, colunas, caminho_saida="sala.png"):
    # cores na ordem: obstaculo, livre, sujeira, robo
    cores = ["#2b2b2b", "#f5f5f0", "#8b5a2b", "#e63946"]
    # mapa de cores, um objeto: ex: cmap(0)
    cmap = ListedColormap(cores) 

    # remapeia os valores (-1,0,1,2) para indices de 0..3 do cmap
    valor_para_indice = {OBSTACULO: 0, LIVRE: 1, SUJEIRA: 2, ROBO: 3}
    grade = [[valor_para_indice[v] for v in linha] for linha in sala]

    grande = linhas * colunas > 1600  # ~40x40 pra cima ja conta como "grande"

    """
    colunas * 0.35: cada coluna/linha "pede" 0.35 polegada de largura. Sala de 20 colunas = 7 polegadas; sala de 150 colunas = 52.5 polegadas
    max(..., 5): mas nunca deixa ficar menor que 5 polegadas (senao uma sala 3x3 sairia minuscula e ilegivel)
    min(..., 20): e nunca deixa passar de 20 polegadas (senao uma sala de 500 colunas geraria uma imagem gigante, pesada e lenta de salvar)
    """
    largura = min(max(colunas * 0.35, 5), 20)
    altura = min(max(linhas * 0.35, 5), 20)

    # cria a figura (fig) e os eixos de desenho (ax) ja com aquele tamanho calculado 
    # fig eh a "folha inteira", ax eh a "area do grafico" dentro dela
    fig, ax = plt.subplots(figsize=(largura, altura))

    """
    grade eh a matriz de numeros (0,1,2,3)
    cmap (colormap) diz qual cor usar pra cada numero
    vmin=0, vmax=3 trava a escala de cores pra sempre usar exatamente as 4 cores da lista, mesmo que a sala nao tenha, por exemplo, nenhum obstaculo 
    interpolation="nearest" impede o matplotlib de "borrar"/suavizar as bordas entre celulas
    """
    ax.imshow(grade, cmap=cmap, vmin=0, vmax=3, interpolation="nearest")

    
    if not grande:
        # grid fino célula a célula só quando cabe na tela sem virar bagunça
        ax.set_xticks([i - 0.5 for i in range(colunas + 1)], minor=True)
        ax.set_yticks([i - 0.5 for i in range(linhas + 1)], minor=True)
        ax.grid(which="minor", color="#00000020", linewidth=0.5)

    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(f"Sala {linhas}x{colunas}")

    legenda = [
        Patch(facecolor=cores[1], edgecolor="gray", label="Livre"),
        Patch(facecolor=cores[0], label="Obstáculo"),
        Patch(facecolor=cores[2], label="Sujeira"),
        Patch(facecolor=cores[3], label="Robô"),
    ]
    ax.legend(handles=legenda, loc="upper center", bbox_to_anchor=(0.5, -0.03),
              ncol=4, frameon=False)

    fig.tight_layout()
    fig.savefig(caminho_saida, dpi=150)
    plt.show()
    plt.close(fig)
    return caminho_saida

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




