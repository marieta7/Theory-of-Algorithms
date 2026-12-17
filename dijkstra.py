# Dijkstra's Algorithm
# Time Complexity: O((V + E) log V)
# Space Complexity: O(V + E)

import heapq

nodes = int(input("Number of nodes - "))
edges = int(input("Number of edges - "))

graph = {}

for i in range(nodes):
    node = input()
    graph[node] = []

for i in range(edges):
    node1, node2, weight = input().split()
    weight = int(weight)

    graph[node1].append((node2, weight))


def dijkstra(graph, start):
    distance = {}
    visited = {}
    for node in graph:
        distance[node] = float("inf")
        visited[node] = False

    distance[start] = 0
    queue = [(0, start)]
  
    while queue:
        cost, current = heapq.heappop(queue)
        if visited[current]:
            continue
        visited[current] = True
        for neighbour, weight in graph[current]:
            if visited[neighbour]:
                continue
            new_distance = cost + weight
            if new_distance < distance[neighbour]:
                distance[neighbour] = new_distance
                heapq.heappush(queue, (new_distance, neighbour))
    return distance
start = input("Starting node - ")

print("Shortest distances:", dijkstra(graph, start))
