import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

# define constantes
LIVRE = 0
OBSTACULO = -1
SUJEIRA = 1
ROBO = 2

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


    """
    grande eh o booleano calculado antes (linhas*colunas > 1600), ou seja, so entra aqui se a sala for pequena
    set_xticks([i - 0.5 ...], minor=True) cria marcacoes "escondidas" (minor ticks) nas bordas entre as celulas, deslocadas em -0.5 porque o centro da primeira celula eh a posicao 0, entao a borda dela fica em -0.5
    ax.grid(which="minor", ...) liga o desenho da grade usando essas marcações minor, com cor #00000020 (preto bem transparente, o 20 no final do hex eh o canal alpha/transparencia
    """
    if not grande:
        # grid fino célula a célula só quando cabe na tela sem virar bagunça
        ax.set_xticks([i - 0.5 for i in range(colunas + 1)], minor=True)
        ax.set_yticks([i - 0.5 for i in range(linhas + 1)], minor=True)
        ax.grid(which="minor", color="#00000020", linewidth=0.5)

    # remove os numeros dos eixos (os "0,1,2,3..." que normalmente aparecem do lado e embaixo de um grafico)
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

    # ajusta espacamentos internso
    fig.tight_layout()
    
    fig.savefig(caminho_saida, dpi=150)
    plt.show()
    plt.close(fig)
    return caminho_saida