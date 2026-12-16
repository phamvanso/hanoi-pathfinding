"""Mạng đường ô tô khu vực trung tâm Hà Nội, dữ liệu OpenStreetMap đầu năm 2018 (giấy phép ODbL)."""
import json
import math
import urllib.request
import zipfile
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
CACHE = DATA_DIR / "hanoi_roads.json"
URL = "https://download.geofabrik.de/asia/vietnam/vietnam-180101-free.shp.zip"
BBOX = (105.76, 20.96, 105.88, 21.07)  # tây, nam, đông, bắc
ROADS = {"motorway", "trunk", "primary", "secondary", "tertiary", "unclassified", "residential", "living_street", "service"}


def haversine(a, b):
    """Khoảng cách đường chim bay giữa hai điểm (lat, lon), tính bằng mét."""
    lat1, lon1, lat2, lon2 = map(math.radians, (*a, *b))
    h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 2 * 6371000 * math.asin(math.sqrt(h))


def build_graph(roads):
    """Đổi danh sách đường thành đồ thị {nút: {nút kề: mét}}; mỗi nút là một tọa độ (lat, lon).

    oneway: "B" hai chiều, "F" một chiều xuôi, "T" một chiều ngược.
    """
    graph = {}
    for road in roads:
        points = [tuple(p) for p in road["points"]]
        for a, b in zip(points, points[1:]):
            if a == b:
                continue
            graph.setdefault(a, {})
            graph.setdefault(b, {})
            d = haversine(a, b)
            if road["oneway"] in ("B", "F"):
                graph[a][b] = d
            if road["oneway"] in ("B", "T"):
                graph[b][a] = d
    return graph


def extract(archive):
    """Lấy các đường ô tô chạm vào khung Hà Nội."""
    import shapefile
    with zipfile.ZipFile(archive) as z:
        name = next(n for n in z.namelist() if "roads" in n and n.endswith(".shp"))[:-4]
        z.extractall(DATA_DIR / "shp", [f"{name}.{ext}" for ext in ("shp", "dbf", "shx")])
    roads = []
    with shapefile.Reader(str(DATA_DIR / "shp" / name), encoding="utf-8", encodingErrors="replace") as reader:
        for item in reader.iterShapeRecords(bbox=BBOX):
            if item.record["fclass"].removesuffix("_link") in ROADS:
                roads.append({"oneway": item.record["oneway"], "points": [(y, x) for x, y in item.shape.points]})
    return roads


def load():
    if not CACHE.exists():
        DATA_DIR.mkdir(exist_ok=True)
        archive = DATA_DIR / "vietnam-180101-free.shp.zip"
        if not archive.exists():
            print("Đang tải bản đồ...")
            part = archive.with_suffix(".part")
            urllib.request.urlretrieve(URL, part)
            part.rename(archive)
        CACHE.write_text(json.dumps(extract(archive)), encoding="utf-8")
    return build_graph(json.loads(CACHE.read_text(encoding="utf-8")))
