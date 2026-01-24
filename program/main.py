import sys
import time

import program_tools as tools

if __name__ == "__main__":

    file = sys.argv[1]
    mapa, start, end = tools.read_map(file)
    grafo = tools.build_graph(mapa)

    s = tools.v_position(start[0],start[1], len(mapa[0]))
    t = tools.v_position(end[0], end[1], len(mapa[0]))

    tools.rodar_algoritmo("Dijkstra", tools.dijkstra.dijkstra, grafo, s, t, mapa, len(mapa[0]), "../saida/saida_dijkstra.txt")
    tools.rodar_algoritmo("Bellman-Ford", tools.bellman_ford.bellman_ford, grafo, s, t, mapa, len(mapa[0]), "../saida/saida_bellman_ford.txt")
    tools.rodar_floyd(grafo,s,t,mapa,len(mapa[0]), "../saida/saida_floyd_warshall.txt", 2500)