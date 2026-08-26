import random
from plot_sala import plotar_sala

# define constantes
LIVRE = 0
OBSTACULO = -1
SUJEIRA = 1
ROBO = 2
VISITADA = 3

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
    return sala, x, y

# modifique a sua função acha_caminhos para aceitar apenas casas de fato limpas ou com sujeira
def acha_caminhos(sala, localizacao_robo, caminho):
    linha = localizacao_robo[0]
    coluna = localizacao_robo[1]
    
    # tenta olhar para a Direita
    try:
        if sala[linha][coluna+1] in (LIVRE, SUJEIRA):
            caminho.add((linha, coluna+1))
    except IndexError:
        pass

    # tenta olhar para a Esquerda
    if coluna - 1 >= 0:
        try:
            if sala[linha][coluna-1] in (LIVRE, SUJEIRA):
                caminho.add((linha, coluna-1))
        except IndexError:
            pass

    # tenta olhar para Cima
    if linha - 1 >= 0:
        try:
            if sala[linha-1][coluna] in (LIVRE, SUJEIRA):
                caminho.add((linha-1, coluna))
        except IndexError:
            pass

    # tenta olhar para Baixo
    try:
        if sala[linha+1][coluna] in (LIVRE, SUJEIRA):
            caminho.add((linha+1, coluna))
    except IndexError:
        pass

    return caminho

# função andar adaptada para DFS com Backtracking usando a própria matriz para memória
def andar(sala, caminho, localizacao_robo):
    linha_atual, coluna_atual = localizacao_robo
    
    # se a posição atual do robô for uma sujeira, limpa ela
    if sala[linha_atual][coluna_atual] == SUJEIRA:
        print(f"Robo limpou sujeira em {localizacao_robo}")
        
    # marca a posição atual como VISITADA para o robô nunca voltar voluntariamente nela
    sala[linha_atual][coluna_atual] = VISITADA
    
    # procura opções válidas ao redor (apenas LIVRE ou SUJEIRA serão retornados)
    caminho.clear()
    caminho = acha_caminhos(sala, localizacao_robo, caminho)
    
    # transforma em lista
    opcoes = list(caminho)
    
    for nova_posicao in opcoes:
        # move o robô visualmente para a nova casa
        sala[nova_posicao[0]][nova_posicao[1]] = ROBO
        print(f"Robo se moveu para a posição {nova_posicao}")
        
        # plota a sala salvando o arquivo
        plotar_sala(sala, linhas, colunas)
        
        # chamada recursiva: vai mais fundo na árvore de decisão (DFS)
        andar(sala, caminho, nova_posicao)
        
        # BACKTRACKING: se o robô voltar aqui, significa que aquele caminho morreu.
        # ele volta a sua posição física para a casa atual para testar os outros vizinhos do loop
        sala[linha_atual][coluna_atual] = ROBO
        print(f"Robo retornou (backtracking) para {localizacao_robo}")
        plotar_sala(sala, linhas, colunas)

        

if __name__ == "__main__":
    linhas, colunas = le_dimensoes()

    sala = [[LIVRE for _ in range(colunas)] for _ in range(linhas)]
    sala, qtd_obstaculos, qtd_sujeira = plotar_obstaculos_e_sujeiras(sala, linhas, colunas)
    sala, x, y = posicionar_robo(sala, linhas, colunas)
    caminho_arquivo = plotar_sala(sala, linhas, colunas)

    localizacao_robo = (x, y)
    caminho = set()
    andar(sala, caminho, localizacao_robo)

    """
    contador_sujeira, contador_obstaculos = conferir_sala(sala, linhas, colunas)

    print(f"Sujeiras: {contador_sujeira}")
    print(f"Obstaculos: {contador_obstaculos}")
    """
    


    """
    - busca em profundidade (DFS) para percorrer a sala e limpar a sujeira
    - a cada recursão o robo se move para uma posição adjacente (cima, baixo, esquerda, direita) que não seja um obstáculo e ainda não tenha sido visitada
    - quando o robo encontra uma sujeira, ele a limpa e continua a busca
    - a busca termina quando todas as sujeiras forem limpas ou não houver mais posições adjacentes para visitar
    - a função retorna o caminho percorrido pelo robo e a quantidade de sujeiras limpas

    - implementação da DFS:
    - OBS: o robo não pode saber o tamanho da sala, nem a quantidade de sujeiras e obstáculos, ele só sabe a posição atual e as posições adjacentes
    - a cada movimento, o robo deve marcar a posição atual como visitada para não voltar para ela
    - as posiçoes são representadas por uma tupla (x, y) onde x é a linha e y é a coluna e ficam armazenadas em um conjunto de visitados.

    - conjunto: Criação: meu_set = {1, 2, 3} ou vazio = set() (nunca use {} sozinho, pois cria um dicionário).
        Adicionar itens: Use o método .add(item).
        Remover itens: Use .remove(item) ou .discard(item).
        Sem ordem e índices: Não é possível acessar elementos por posições numéricas (índices).
    
    - a função DFS deve receber como parâmetros a sala, a posição atual do robo, o conjunto de visitados, o caminho percorrido e a quantidade de sujeiras limpas.
    - a cada recursão, a função deve verificar se a posição atual é uma sujeira, se sim, limpar e incrementar o contador de sujeiras limpas.

    - mover robo: se a posição de destino não for obstáculo, não tiver sido visitada e estiver dentro dos limites da sala, o robo pode se mover para essa posição.
        Se não tiver posição valida para mover, esse é o caso base da recursão, o robo agora vai resolver pendencias, ou seja, voltar para a posição anterior e tentar outro caminho.

    - o caminho correto é o que for retornado pela função DFS, que é uma lista de tuplas representando as posições percorridas pelo robo.

    ENTREGA 2: Fazer o robo se mover.
    """




