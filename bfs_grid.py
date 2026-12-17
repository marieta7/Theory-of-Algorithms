# BFS Shortest Path on Grid
# Time Complexity: O(R * C)
# Space Complexity: O(R * C)

from collections import deque

rows = int(input("Number of rows - "))
columns = int(input("Number of columns - "))

matrix = []
visited = []

for i in range(rows):
    matrix.append(input())
    visited.append([False] * columns)

for i in range(rows):
    for j in range(columns):
        if matrix[i][j] == "S":
            start_row = i
            start_column = j

row_queue = deque()
column_queue = deque()

move_count = 0
nodes_left_in_layer = 1
nodes_in_next_layer = 0
reached_end = False

dr = [-1, 1, 0, 0]
dc = [0, 0, 1, -1]


def explore_neighbours(row, column):
    global nodes_in_next_layer

    for i in range(4):
        new_row = row + dr[i]
        new_column = column + dc[i]

        if new_row < 0 or new_column < 0:
            continue

        if new_row >= rows or new_column >= columns:
            continue

        if visited[new_row][new_column]:
            continue

        if matrix[new_row][new_column] == "#":
            continue

        row_queue.append(new_row)
        column_queue.append(new_column)

        visited[new_row][new_column] = True
        nodes_in_next_layer += 1


def solve():
    global move_count
    global nodes_left_in_layer
    global nodes_in_next_layer
    global reached_end
    row_queue.append(start_row)
    column_queue.append(start_column)
    visited[start_row][start_column] = True
    while row_queue:
        row = row_queue.popleft()
        column = column_queue.popleft()
        if matrix[row][column] == "E":
            reached_end = True
            break
        explore_neighbours(row, column)
        nodes_left_in_layer -= 1
        if nodes_left_in_layer == 0:
            nodes_left_in_layer = nodes_in_next_layer
            nodes_in_next_layer = 0
            move_count += 1

    if reached_end:
        return move_count
    return -1
print("Minimum moves:", solve())
