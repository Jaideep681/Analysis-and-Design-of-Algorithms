def hamiltonian(graph, path, pos):
    n = len(graph)

    if pos == n:
        return graph[path[pos - 1]][path[0]] == 1

    for v in range(1, n):
        if graph[path[pos - 1]][v] == 1 and v not in path:
            path[pos] = v

            if hamiltonian(graph, path, pos + 1):
                return True

            path[pos] = -1

    return False


n = int(input("Enter number of vertices: "))

print("Enter adjacency matrix:")
graph = [list(map(int, input().split())) for _ in range(n)]

path = [-1] * n
path[0] = 0

if hamiltonian(graph, path, 1):
    print("Hamiltonian Cycle:", path + [0])
else:
    print("No Hamiltonian Cycle exists")