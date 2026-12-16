import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from osm import build_graph
from search import astar, bfs, length, ucs

# A-B-D ít cạnh nhưng dài 11; A-C-E-D nhiều cạnh nhưng ngắn 3
G = {"A": {"B": 1, "C": 1}, "B": {"D": 10}, "C": {"E": 1}, "E": {"D": 1}, "D": {}}


def test_bfs_takes_fewest_edges_but_ucs_and_astar_take_shortest():
    assert bfs(G, "A", "D")[0] == ["A", "B", "D"]
    h = {"A": 3, "B": 5, "C": 2, "E": 1, "D": 0}.get
    assert ucs(G, "A", "D")[0] == astar(G, "A", "D", h)[0] == ["A", "C", "E", "D"]
    assert length(G, ["A", "C", "E", "D"]) == 3


def test_no_route():
    assert ucs(G, "D", "A")[0] is None


def test_oneway_street_has_no_return_edge():
    a, b = (21.0, 105.8), (21.0, 105.801)
    g = build_graph([{"oneway": "F", "points": [a, b]}])
    assert b in g[a] and a not in g[b]
    g = build_graph([{"oneway": "B", "points": [a, b]}])
    assert b in g[a] and a in g[b]
