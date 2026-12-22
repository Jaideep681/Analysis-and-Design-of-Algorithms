from itertools import permutations

d = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

cities = [0, 1, 2, 3]

min_distance = 9999
best_route = []

for route in permutations(cities):
    distance = 0

    for i in range(3):
        distance += d[route[i]][route[i + 1]]

    # Return to starting city
    distance += d[route[3]][route[0]]

    if distance < min_distance:
        min_distance = distance
        best_route = route

print("Minimum Distance:", min_distance)
print("Best Route:", best_route)
