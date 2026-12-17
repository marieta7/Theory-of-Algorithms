# Breadth First Search (BFS)
# Time Complexity: O(V + E)
# Space Complexity: O(V)

from collections import deque

nodes = int(input("Number of nodes - "))
edges = int(input("Number of edges - "))
graph = {}
for i in range(nodes):
    node = input()
    graph[node] = []

for i in range(edges):
    node1, node2 = input().split()
    graph[node1].append(node2)
    graph[node2].append(node1)
  
def bfs(graph, start):
    visited = {}
    for node in graph:
        visited[node] = False
    queue = deque([start])
    visited[start] = True
    while queue:
        current = queue.popleft()
        print(current, end=" ")
        for neighbour in graph[current]:
            if not visited[neighbour]:
                visited[neighbour] = True
                queue.append(neighbour)

    return visited
  
start = input("Starting node - ")
bfs(graph, start)
