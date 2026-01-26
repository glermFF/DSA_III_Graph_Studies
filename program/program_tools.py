import time

import adjacency_list as adjacency_list
import adjacency_matrix as adjacency_matrix
import dijkstra as dijkstra
import bellman_ford as bellman_ford
from floyd_warshall import floyd_warshall

def read_map(arquivo): # Leitura do Mapa

    with open(arquivo, 'r') as f:
        lines = f.readlines()

        for i in range(len(lines)):
            lines[i] = lines[i].strip()

    start = None
    end = None

    # Varre o mapa linha a linha para encontrar 'I' e 'F'
    for i in range(len(lines)):
        for j in range(len(lines[i])):
            if lines[i][j] == 'I':
                start = (i, j)
            elif lines[i][j] == 'F':
                end = (i, j)

    return lines, start, end

def v_position(i,j,colunas): #Converte coordenadas 2D (i, j) em índice de vértice linear
    return i * colunas + j

def build_graph(mapa): # Contrução do Grafo pelo mapa de entrada   

    PESO = {
        "G":1,
        "S":3,
        "W":5,
        "I":0,
        "F":0
    }
    rows = len(mapa)
    cols = len(mapa[0])
    v_num = rows * cols

    # Grafo baseado em lista de adjacências
    grafo = adjacency_list.ListaAdjacencias(v_num)

    # Movimentos possíveis: cima, baixo, esquerda, direita
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for i in range(rows):
        for j in range(cols):
            current_cell = mapa[i][j]
            # Pula paredes
            if current_cell == '#':
                continue

            u = v_position(i, j, cols)

            for move in moves:
                di, dj = i + move[0], j + move[1]
                if 0 <= di < rows and 0 <= dj < cols:
                    neighbor_cell = mapa[di][dj]
                    if neighbor_cell == '#':
                        continue
                    
                    v = di * cols + dj
                    weight = PESO[neighbor_cell]
                    # adiciona aresta direcionada u -> v com peso
                    grafo.addAresta(u, v, weight)
                    
    return grafo

def marcar_caminho(mapa, caminho, colunas): #Marca o caminho encontrado no mapa substituindo as células do caminho por '*'

    novo = [list(linha) for linha in mapa] 

    if not caminho:
        return novo

    # Ignora primeiro e último (I e F)
    for v in caminho[1:-1]:
        i = v // colunas
        j = v % colunas
        if novo[i][j] not in ("I", "F"):
            novo[i][j] = "*"

    return novo

def reconstruir_caminho(prev, start, end): #Reconstrói o caminho de `start` até `end` a partir do vetor `prev`

    caminho = []
    atual = end

    while atual is not None:
        caminho.append(atual)
        if atual == start:
            break
        atual = prev[atual]

    # Verifica se alcançou a origem
    if len(caminho) == 0 or caminho[-1] != start:
        return []

    caminho.reverse()
    return caminho

def reconstruir_caminho_floyd(prev, start, end): #Reconstrói caminho entre `start` e `end` usando a matriz `prev` retornada no Floyd-Warshall
        
    if prev[start][end] is None:
        return []

    caminho = [end]
    atual = end

    while atual != start:
        atual = prev[start][atual]
        if atual is None:
            return []
        caminho.append(atual)

    caminho.reverse()
    return caminho

def salvar_mapa(caminho_arquivo, mapa): #Salva o mapa (lista de listas de chars) em um arquivo de saída
    with open(caminho_arquivo, "w", encoding="utf-8") as f:
        for linha in mapa:
            f.write("".join(linha) + "\n")

def rodar_algoritmo(nome, func, grafo, s, t, mapa, colunas, arquivo_saida): #Executa algoritmo de caminho (Dijkstra, Bellman-Ford)
    
    print(f"Algoritmo de {nome}: ")
    inicio = time.time()
    dist, prev = func(grafo,s)
    fim = time.time()

    # Se distância é infinita, não há caminho
    if dist[t] == float("inf"):
        print ("Custo:Infinito")
        print(f"Tempo de execução: {fim - inicio: .6f} s")
        print("-" * 55)
        return
    
    caminho_vertices = reconstruir_caminho(prev,s,t)
    mapa_saida = marcar_caminho(mapa,caminho_vertices,colunas)
    salvar_mapa(arquivo_saida, mapa_saida)

    print(f"Custo: {dist[t]}")
    print(f"Tempo execução: {fim - inicio: .6} s")
    print("-" * 55)

def rodar_floyd(grafo, s, t, mapa, colunas, arquivo_saida,limite_vertices = 2500):
    
    n = grafo.numVertices
    print("Algoritmo de Floyd Warshall:")

    if n > limite_vertices:
        print(f"Tempo limite (V ={n} > {limite_vertices})")
        print("-" * 55)
        return 

    inicio = time.time()
    dist, prev = floyd_warshall(grafo)
    fim = time.time()

    custo = dist[s][t]
    if custo == float("inf"): 
       print(f"Custo: Infinito")
       print(f"Tempo execução: {fim - inicio: .6} s")
       print("-" * 55)
       return 
    
    caminho_vertices = reconstruir_caminho_floyd(prev,s,t)
    mapa_saida = marcar_caminho(mapa,caminho_vertices,colunas)
    salvar_mapa(arquivo_saida, mapa_saida)
    
    print(f"Custo:{custo}")
    print(f"Tempo execução: {fim - inicio: .6} s")
    print("-" * 55)