# Bellman-Ford Algorithm
# Time Complexity: O(V * E)
# Auxiliary Space Complexity: O(V)

nodes = int(input("Number of nodes - "))
edges = int(input("Number of edges - "))

vertices = []
graph = []

for i in range(nodes):
    node = input()
    vertices.append(node)

for i in range(edges):
    node1, node2, weight = input().split()
    weight = int(weight)

    graph.append((node1, node2, weight))

def bellman_ford(vertices, graph, start):
    distance = {}
    for node in vertices:
        distance[node] = float("inf")
    distance[start] = 0
    for i in range(len(vertices) - 1):
        changed = False
        for node1, node2, weight in graph:
            if distance[node1] + weight < distance[node2]:
                distance[node2] = distance[node1] + weight
                changed = True
        if not changed:
            break
    for i in range(len(vertices)):
        for node1, node2, weight in graph:
            if distance[node1] + weight < distance[node2]:
                distance[node2] = float("-inf")

    return distance


start = input("Starting node - ")

print("Shortest distances:", bellman_ford(vertices, graph, start))
