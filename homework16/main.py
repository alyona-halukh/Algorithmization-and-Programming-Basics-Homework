from collections import deque
import heapq
from typing import Dict, List, Optional, Tuple


def bfs(graph: List[List[int]], start: int) -> None:
    visited = {start}
    queue: deque[int] = deque([start])

    while queue:
        vertex = queue.popleft()
        print(f"BFS відвідано: {vertex}")

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)


def dfs(graph: List[List[int]], start: int) -> None:
    visited: set[int] = set()

    def _dfs_rec(vertex: int) -> None:
        visited.add(vertex)
        print(f"DFS відвідано: {vertex}")
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                _dfs_rec(neighbor)

    _dfs_rec(start)


def dijkstra_shortest_path(
    weighted_graph: Dict[str, List[Tuple[str, float]]],
    start: str,
    goal: str,
) -> Tuple[Optional[float], List[str]]:
    if start not in weighted_graph or goal not in weighted_graph:
        return None, []

    distances: Dict[str, float] = {node: float("inf") for node in weighted_graph}
    previous: Dict[str, Optional[str]] = {node: None for node in weighted_graph}
    distances[start] = 0.0

    pq: List[Tuple[float, str]] = [(0.0, start)]

    while pq:
        current_cost, u = heapq.heappop(pq)

        if current_cost > distances[u]:
            continue

        if u == goal:
            break

        for v, weight in weighted_graph[u]:
            if weight < 0:
                raise ValueError("Алгоритм Дейкстри працює лише з невід'ємними вагами ребер.")
            new_cost = current_cost + weight
            if new_cost < distances[v]:
                distances[v] = new_cost
                previous[v] = u
                heapq.heappush(pq, (new_cost, v))

    if distances[goal] == float("inf"):
        return None, []

    path: List[str] = []
    curr: Optional[str] = goal
    while curr is not None:
        path.append(curr)
        curr = previous[curr]
    path.reverse()

    return distances[goal], path


if __name__ == "__main__":
    graph = [
        [1, 2],
        [3, 4],
        [5],
        [],
        [5],
        [],
    ]
    start = 0

    print("Для обхіду графу ушир:")
    bfs(graph, start)

    print("\nДля пошуку углиб:")
    dfs(graph, start)

    # Оптимізація маршруту доставки товарів (Алгоритм Дейкстри)
    delivery_network: Dict[str, List[Tuple[str, float]]] = {
        "Склад": [("Хаб_А", 4.0), ("Хаб_Б", 2.0)],
        "Хаб_А": [("Клієнт", 5.0)],
        "Хаб_Б": [("Хаб_А", 1.0), ("Хаб_В", 3.0), ("Клієнт", 9.0)],
        "Хаб_В": [("Клієнт", 2.0)],
        "Клієнт": [],
    }

    cost, route = dijkstra_shortest_path(delivery_network, "Склад", "Клієнт")
    print("\nОптимізація маршруту доставки (Дейкстра):")
    print(f"Маршрут: {' -> '.join(route)}")
    print(f"Вартість / час / відстань: {cost}")