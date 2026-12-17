# Floyd-Warshall Algorithm
# Time Complexity: O(V^3)
# Space Complexity: O(V^2)

nodes = int(input("Number of nodes - "))
edges = int(input("Number of edges - "))

matrix = []
for i in range(nodes):
    matrix.append([float("inf")] * nodes)

for i in range(nodes):
    matrix[i][i] = 0

for i in range(edges):
    node1, node2, weight = map(int, input().split())
    matrix[node1][node2] = min(matrix[node1][node2], weight)
def floyd_warshall(matrix):
    nodes = len(matrix)
    distance = []
    for row in matrix:
        distance.append(row.copy())
    for k in range(nodes):
        for i in range(nodes):
            for j in range(nodes):
                new_distance = distance[i][k] + distance[k][j]
                if new_distance < distance[i][j]:
                    distance[i][j] = new_distance
    return distance
result = floyd_warshall(matrix)
print("Shortest distances:")
for row in result:
    print(row)
