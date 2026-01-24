import heapq

def dijkstra(grafo, start):

    n = grafo.numVertices
    dist = [float('infinity')] * n
    prev = [None] * n

    dist[start] = 0
    fila = [(0, start)]

    while fila :
        dist_u, u = heapq.heappop(fila)

        if dist_u > dist[u]:
            continue

        for(v,peso) in grafo.vizinhos(u):
            if dist[v] > dist[u] + peso:
                dist[v] = dist[u] + peso
                prev[v] = u 
                heapq.heappush(fila, (dist[v], v))

    return dist,prev 