import math 

def floyd_warshall(grafo): 
     n = grafo.numVertices
     dist = [[math.inf] * n for i in range(n)]
     prev = [[None] * n for i in range(n)]

     for i in range(n) :
        dist[i][i] = 0
        dist[i][i] = i

        for u in range(n) : 
            for(v,peso) in grafo.vizinhos(u):
                dist[u][v] = peso
                prev[u][v] = u

     for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k]  + dist[k][j]
                    prev[i][j] = prev[k][j]


     return dist,prev