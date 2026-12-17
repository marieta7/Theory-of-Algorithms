# Topological Sort using DFS
# Time Complexity: O(V + E)
# Space Complexity: O(V)

nodes = int(input("Number of nodes - "))
edges = int(input("Number of edges - "))

graph = {}
visited = {}
order = []

for i in range(nodes):
    node = input()
    graph[node] = []
    visited[node] = False

for i in range(edges):
    node1, node2 = input().split()
    graph[node1].append(node2)

def topological_sort(current):
    visited[current] = True
    for neighbour in graph[current]:
        if not visited[neighbour]:
            topological_sort(neighbour)
    order.append(current)

for node in graph:
    if not visited[node]:
        topological_sort(node)
order.reverse()
print("Topological order:", order)
