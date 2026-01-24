import math 

def bellman_ford(grafo,origem): 
    
    n = grafo.numVertices
    dist = [math.inf] * n 
    prev = [None] * n

    dist[origem] = 0

    for i in range(n - 1) :
        atualizou = False

        for u in range(n) : 
            for(v,peso) in grafo.vizinhos(u):
                if dist[u] != math.inf and dist[v] > dist[u] + peso:
                    dist[v] = dist[u] + peso
                    prev[v] = u
                    atualizou = True

        if not atualizou:
                break


    return dist,prev
