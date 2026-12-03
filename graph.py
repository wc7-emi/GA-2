class Graph:
    def __init__(self):
        self.adjacency_list = {}

    def add_edge(self, u, v, weight=1):
        if u not in self.adjacency_list:
            self.adjacency_list[u] = []
        if v not in self.adjacency_list:
            self.adjacency_list[v] = []
        self.adjacency_list[u].append((v, weight))
        self.adjacency_list[v].append((u, weight))

    def add_vertex(self, vertex):
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = []

    def get_neighbors(self, vertex):
        return self.adjacency_list.get(vertex, [])

    def get(self, vertex, default=None):
        return self.adjacency_list.get(vertex, default)

    def keys(self):
        return self.adjacency_list.keys()
