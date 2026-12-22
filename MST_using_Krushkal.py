# MST using Kruskal's Algorithm
# Kruskal’s algorithm is a greedy algorithm that finds the Minimum Spanning Tree (MST) of a connected, undirected, weighted graph.
V = 5
edges = [
    (0, 1, 2),
    (0, 3, 6),
    (1, 2, 3),
    (1, 3, 8),
    (1, 4, 5),
    (2, 4, 7),
    (3, 4, 9)
]
parent = list(range(V))
def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]
def union(x, y):
    parent[find(x)] = find(y)
edges.sort(key=lambda edge: edge[2])
mst_cost = 0
edge_count = 0
print("Edge\tWeight")
for u, v, weight in edges:
    if find(u) != find(v):
        union(u, v)
        print(f"{u} - {v}\t{weight}")
        mst_cost += weight
        edge_count += 1
        if edge_count == V - 1:
            break
print("Total MST cost:", mst_cost)