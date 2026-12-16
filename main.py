# Multi-source Dijkstra over every map in the one input file.
# Heap entries pack (distance, node) into one integer, distance
# shifted past the node bits (N <= 5000 < 8192), so heap compares
# are plain integer compares and stale entries are easy to spot.
import os
from heapq import heapify, heappop, heappush

input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
name = os.listdir(input_dir)[0]
with open(os.path.join(input_dir, name), "rb") as handle:
    numbers = list(map(int, handle.read().split()))

answers = []
pos = 1
for _ in range(numbers[0]):
    node_count, road_count, hub_count = numbers[pos:pos + 3]
    pos += 3
    hubs = numbers[pos:pos + hub_count]
    pos += hub_count
    roads = [[] for _ in range(node_count)]
    for _ in range(road_count):
        roads[numbers[pos]].append((numbers[pos + 1], numbers[pos + 2]))
        pos += 3
    dist = [1 << 62] * node_count
    heap = list(hubs)
    for hub in hubs:
        dist[hub] = 0
    heapify(heap)
    reached = 0
    total = 0
    while heap:
        packed = heappop(heap)
        node = packed & 8191
        here = packed >> 13
        if here != dist[node]:
            continue
        reached += 1
        total += here
        for nxt, length in roads[node]:
            cand = here + length
            if cand < dist[nxt]:
                dist[nxt] = cand
                heappush(heap, (cand << 13) | nxt)
    answers.append(f"{reached} {total}")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
with open(os.path.join(output_dir, out_name), "w") as handle:
    handle.write("\n".join(answers) + "\n")
