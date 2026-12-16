"""So sánh bốn thuật toán trên các cặp điểm ngẫu nhiên và vẽ một ví dụ."""
import csv
import random
import statistics as st
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from osm import haversine, load
from search import astar, bfs, greedy, length, ucs

OUT = Path(__file__).parent / "results"
PAIRS, MIN_DISTANCE = 200, 2000
ALGORITHMS = {"BFS": lambda g, s, t, h: bfs(g, s, t), "UCS": ucs, "Greedy": greedy, "A*": astar}
PLACES = {"Hồ Gươm": (21.0287, 105.8524), "PTIT Hà Đông": (20.9809, 105.7874)}


def main():
    OUT.mkdir(exist_ok=True)
    graph = load()
    print("Số nút:", len(graph), "số cạnh:", sum(map(len, graph.values())))
    rng, nodes = random.Random(42), sorted(graph)
    runs = {name: [] for name in ALGORITHMS}
    done = 0
    while done < PAIRS:
        s, t = rng.sample(nodes, 2)
        if haversine(s, t) < MIN_DISTANCE:
            continue
        h = lambda n: haversine(n, t)
        best = ucs(graph, s, t)[0]
        if best is None:  # hai điểm không thông nhau
            continue
        optimal = length(graph, best)
        for name, algo in ALGORITHMS.items():
            start = time.perf_counter()
            path, expanded = algo(graph, s, t, h)
            ms = 1000 * (time.perf_counter() - start)
            runs[name].append((expanded, length(graph, path) / optimal, ms))
        done += 1
    with open(OUT / "benchmark.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["thuật toán", "số nút mở (trung bình)", "độ dài so với tối ưu", "thời gian trung bình (ms)"])
        for name, r in runs.items():
            row = [name, round(st.mean(x[0] for x in r)), round(st.mean(x[1] for x in r), 4), round(st.mean(x[2] for x in r), 1)]
            w.writerow(row); print(row)

    s, t = (min(graph, key=lambda n: haversine(n, p)) for p in PLACES.values())
    path, _ = astar(graph, s, t, lambda n: haversine(n, t))
    plt.figure(figsize=(7, 7))
    for a in graph:
        for b in graph[a]:
            plt.plot([a[1], b[1]], [a[0], b[0]], c="#cccccc", lw=0.3) if a < b else None
    plt.plot([n[1] for n in path], [n[0] for n in path], c="crimson", lw=2)
    plt.title(f"{' đến '.join(PLACES)}: {length(graph, path) / 1000:.1f} km"); plt.axis("off")
    plt.tight_layout(); plt.savefig(OUT / "example.png", dpi=130)
    print("Ví dụ:", round(length(graph, path) / 1000, 1), "km")


if __name__ == "__main__":
    main()
