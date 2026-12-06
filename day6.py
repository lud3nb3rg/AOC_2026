from collections import defaultdict, deque
from pprint import pp

import math


def bfs(adjacency_list, start):
    """Unweighted shortest-path distances from start to every reachable node."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in adjacency_list[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)
    return dist


def part1():
    adjacency_list = defaultdict(list)
    with open("day6.txt") as f:
        lines = f.readlines()
    for line in lines:
        origin, dests = line.strip().split("-")
        for dest in dests.split(","):
            adjacency_list[origin].append(dest)
            adjacency_list[dest].append(origin)
    corners = [k for k, v in adjacency_list.items() if len(v) == 2]
    # Only distances from the 4 corners are needed: one BFS per corner
    # (O(V+E) each) instead of all-pairs Floyd-Warshall (O(V^3)).
    corner_dists = [bfs(adjacency_list, c) for c in corners[:4]]
    inf = float("inf")
    for k in adjacency_list:
        d0 = corner_dists[0].get(k, inf)
        if all(d.get(k, inf) == d0 for d in corner_dists[1:]):
            return k


def part2():
    anchors = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    adjacency_list = defaultdict(list)
    with open("day6.txt") as f:
        lines = f.readlines()
    for line in lines:
        origin, dests = line.strip().split("-")
        for dest in dests.split(","):
            adjacency_list[origin].append(dest)
            adjacency_list[dest].append(origin)
    n = math.isqrt(len(adjacency_list))
    corners = [k for k, v in adjacency_list.items() if len(v) == 2]
    a = corners[0]
    dist_a = bfs(adjacency_list, a)
    # Pick a corner on the same edge as a (n-1 steps away, not the opposite corner).
    b = next(c for c in corners[1:] if dist_a[c] == n - 1)
    dist_b = bfs(adjacency_list, b)
    # Put a at (0, 0) and b at (n-1, 0). For a light at (x, y):
    #   dist_a = x + y   and   dist_b = (n-1-x) + y
    local = {
        k: (
            (dist_a[k] - dist_b[k] + n - 1) // 2,
            (dist_a[k] + dist_b[k] - (n - 1)) // 2,
        )
        for k in adjacency_list
    }

    # Try the 8 rotations/flips of the square; for each, the shift is fixed by
    # the first anchor and must also line up the other anchors.
    symmetries = [
        lambda x, y: (x, y),
        lambda x, y: (-y, x),
        lambda x, y: (-x, -y),
        lambda x, y: (y, -x),
        lambda x, y: (-x, y),
        lambda x, y: (y, x),
        lambda x, y: (x, -y),
        lambda x, y: (-y, -x),
    ]
    (first, first_pos), *rest = anchors.items()
    for sym in symmetries:
        fx, fy = sym(*local[first])
        dx, dy = first_pos[0] - fx, first_pos[1] - fy
        if all(
            (sym(*local[k])[0] + dx, sym(*local[k])[1] + dy) == pos for k, pos in rest
        ):
            tx, ty = sym(*local["2026"])
            return tx + dx, ty + dy
