"""Các thuật toán tìm kiếm: BFS, UCS, Greedy, A*."""
import heapq
from collections import deque


def _path(parent, goal):
    path = [goal]
    while parent[path[-1]] is not None:
        path.append(parent[path[-1]])
    return path[::-1]


def bfs(graph, start, goal):
    """Ít cạnh nhất, không quan tâm độ dài."""
    parent, queue, expanded = {start: None}, deque([start]), 0
    while queue:
        node = queue.popleft()
        expanded += 1
        if node == goal:
            return _path(parent, goal), expanded
        for nxt in graph[node]:
            if nxt not in parent:
                parent[nxt] = node
                queue.append(nxt)
    return None, expanded


def best_first(graph, start, goal, priority):
    """Khung chung: mỗi lần mở nút có priority(g, nút) nhỏ nhất.

    UCS: f = g.  Greedy: f = h.  A*: f = g + h.
    """
    g, parent, closed = {start: 0.0}, {start: None}, set()
    heap = [(priority(0.0, start), start)]
    while heap:
        _, node = heapq.heappop(heap)
        if node in closed:
            continue
        closed.add(node)
        if node == goal:
            return _path(parent, goal), len(closed)
        for nxt, cost in graph[node].items():
            new = g[node] + cost
            if nxt not in closed and new < g.get(nxt, float("inf")):
                g[nxt], parent[nxt] = new, node
                heapq.heappush(heap, (priority(new, nxt), nxt))
    return None, len(closed)


def ucs(graph, start, goal, h=None):
    return best_first(graph, start, goal, lambda g, n: g)


def greedy(graph, start, goal, h):
    return best_first(graph, start, goal, lambda g, n: h(n))


def astar(graph, start, goal, h):
    """Tối ưu khi h không vượt quá chi phí thật; đường chim bay luôn thỏa điều kiện này."""
    return best_first(graph, start, goal, lambda g, n: g + h(n))


def length(graph, path):
    return sum(graph[a][b] for a, b in zip(path, path[1:]))
