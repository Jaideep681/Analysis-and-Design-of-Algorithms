import heapq

n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

graph = [[] for _ in range(n)]

for i in range(e):
    u, v, w = map(int, input("Enter edge (u v weight): ").split())
    graph[u].append((v, w))
    graph[v].append((u, w))

source = int(input("Enter source vertex: "))

dist = [float('inf')] * n
dist[source] = 0

pq = [(0, source)]

while pq:
    d, u = heapq.heappop(pq)

    if d > dist[u]:
        continue

    for v, w in graph[u]:
        if dist[v] > d + w:
            dist[v] = d + w
            heapq.heappush(pq, (dist[v], v))

print("Shortest distances from source", source, ":")
for i in range(n):
    print(source, "to", i, "=", dist[i])