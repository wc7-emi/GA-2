from dijkstra import dijkstra
from tqdm import tqdm

def calculate_closeness(graph, source):
    distances = dijkstra(graph, source)
    total = sum(distances.values())

    if total == 0:
        return 0.0
    
    return (len(distances) - 1) / total


def calculate_all_closeness(graph):
    vertices = list(graph.keys())
    results = {}

    for source in tqdm(
        vertices,
        desc="Calculating closeness",
        unit="vertex",
        bar_format="{desc}: {n_fmt}/{total_fmt} [{elapsed} elapsed, {rate_fmt}]"
    ):
        results[source] = calculate_closeness(graph, source)

    return results
