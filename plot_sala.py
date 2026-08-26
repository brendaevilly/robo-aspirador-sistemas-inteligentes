import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

# define constantes
LIVRE = 0
OBSTACULO = -1
SUJEIRA = 1
ROBO = 2
VISITADA = 3

def plotar_sala(sala, linhas, colunas, caminho_saida="sala.png"):
    # Cores na ordem dos índices: 0=obstaculo, 1=livre, 2=sujeira, 3=robo, 4=visitada
    cores = ["#2b2b2b", "#f5f5f0", "#8b5a2b", "#e63946", "#d1d1e0"]
    cmap = ListedColormap(cores) 

    # Mapeamos as constantes para os índices corretos da lista de cores
    valor_para_indice = {OBSTACULO: 0, LIVRE: 1, SUJEIRA: 2, ROBO: 3, VISITADA: 4}
    grade = [[valor_para_indice[v] for v in linha] for linha in sala]

    grande = linhas * colunas > 1600

    largura = min(max(colunas * 0.35, 5), 20)
    altura = min(max(linhas * 0.35, 5), 20)

    fig, ax = plt.subplots(figsize=(largura, altura))

    # CORREÇÃO AQUI: Alterado vmax=3 para vmax=4 para acomodar a cor 'visitada' sem distorcer o robô e sujeira
    ax.imshow(grade, cmap=cmap, vmin=0, vmax=4, interpolation="nearest")

    if not grande:
        ax.set_xticks([i - 0.5 for i in range(colunas + 1)], minor=True)
        ax.set_yticks([i - 0.5 for i in range(linhas + 1)], minor=True)
        ax.grid(which="minor", color="#00000020", linewidth=0.5)

    ax.set_xticks([])
    ax.set_yticks([])

    ax.set_title(f"Sala {linhas}x{colunas}")

    # Atualizado para incluir o indicador de casa Visitada na legenda da imagem
    legenda = [
        Patch(facecolor=cores[1], edgecolor="gray", label="Livre"),
        Patch(facecolor=cores[0], label="Obstáculo"),
        Patch(facecolor=cores[2], label="Sujeira"),
        Patch(facecolor=cores[3], label="Robô"),
        Patch(facecolor=cores[4], label="Visitada"),
    ]
    ax.legend(handles=legenda, loc="upper center", bbox_to_anchor=(0.5, -0.03),
              ncol=5, frameon=False)

    fig.tight_layout()
    
    fig.savefig(caminho_saida, dpi=150)
    plt.close(fig)
    return caminho_saida
