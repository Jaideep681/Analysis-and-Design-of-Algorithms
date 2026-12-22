# Minimum Spanning Tree using Prim's Algorithm 
#Prim’s algorithm is a greedy algorithm used to find a Minimum Spanning Tree (MST) of a connected, undirected, weighted graph.
V = 5
graph = [
    [0, 2, 0, 6, 0],
    [2, 0, 3, 8, 5],
    [0, 3, 0, 0, 7],
    [6, 8, 0, 0, 9],
    [0, 5, 7, 9, 0]
]
selected = [False] * V
selected[0] = True
print("Edge \tWeight")
total_cost = 0
for _ in range(V - 1):
    minimum = float('inf')
    x = 0
    y = 0
    for i in range(V):
        if selected[i]:
            for j in range(V):
                if not selected[j] and graph[i][j] != 0:
                    if graph[i][j] < minimum:
                        minimum = graph[i][j]
                        x = i
                        y = j
    print(f"{x} - {y}\t{minimum}")
    total_cost += minimum
    selected[y] = True
print("Total MST cost:", total_cost)