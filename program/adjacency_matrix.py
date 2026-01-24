class MatrizAdjacencias:
    # Inicializa o grafo:
    def __init__(self, v_num): ## Construtor da classe;

        self.v_num = v_num
        self.a_num = 0
        self.grau_vertice = [0] * self.v_num
        self.matrix = []
        # Constroi a matriz com cada valor inciado em 0
        for i in range(self.v_num):
          self.matrix.append([0] * self.v_num)

    # Retorna a ordem do grafo:
    def ordem(self):
        return self.v_num

    # Retorna o tamanho do grafo:
    def tamanho(self):
        return self.a_num

    # Adiciona uma aresta (v1, v2) no grafo:
    # peso é um parametro opcional
    def addAresta(self, v1, v2, peso = 1):
        if self.matrix[v1][v2] == 0:
          self.a_num += 1
          self.grau_vertice[v1] += 1

        self.matrix[v1][v2] = peso

    # retorna True se existe uma aresta (v1,v2) no grafo:
    def possuiAresta(self, v1, v2):
        return self.matrix[v1][v2] != 0

    # retorna (vertice, peso) com os vizinhos de v:
    def vizinhos(self, v):
        viz = []
        for i in range(self.v_num):
          if self.matrix[v][i] != 0:
            viz.append(i)
        return viz

    # retorna o grau (saida) de um vertice:
    def grau(self, v):
      # viz = self.vizinhos(v) --> O(n)
        return self.grau_vertice[v]

    # exibe o grafo no formato de matriz de adjacencias:
    def printGrafo(self):
        for i in range(self.v_num):
          for j in range(self.v_num):
            print(self.matrix[i][j], end= " ")
          print()
