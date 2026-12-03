import heapq
from itertools import count


def dijkstra(graph, source):
    distances = {source: 0}
    order = count()
    queue = [(0, next(order), source)]

    while queue:
        distance, _, node = heapq.heappop(queue)

        if distance != distances[node]:
            continue

        for neighbor, weight in graph.get(node, []):
            new_distance = distance + weight

            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                heapq.heappush(queue, (new_distance, next(order), neighbor))

    return distances
