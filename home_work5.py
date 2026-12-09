def dijkstra(graph, start):
    infinity = float("inf")
    distances = dict.fromkeys(graph, infinity)
    distances[start] = 0
    unvisited = set(graph)

    while unvisited:
        current = min(unvisited, key=distances.__getitem__)
        current_distance = distances[current]
        if current_distance == infinity:
            break

        unvisited.remove(current)
        for neighbor, weight in graph[current].items():
            candidate = current_distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate

    return distances


if __name__ == "__main__":
    graph_weighted = {
        "A": {"B": 3, "C": 6, "D": 1},
        "B": {"A": 3, "E": 8},
        "C": {"A": 6, "D": 4, "E": 4},
        "D": {"A": 1, "C": 4, "E": 12},
        "E": {"B": 8, "C": 4, "D": 12},
    }
    start = "A"
    print(f"Найкоротші відстані: {dijkstra(graph_weighted, start)}")
