from dijkstra import calculate_dijkstra

def calculate_closeness(graph, source):
    distances = calculate_dijkstra(graph, source)
    total = sum(distances.values())
    
    if total == 0:
        return 0.0
    
    return (len(distances) - 1) / total
