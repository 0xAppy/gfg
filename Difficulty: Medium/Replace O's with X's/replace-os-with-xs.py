from collections import deque

class Solution:
    def fill(self, grid: list[list[int]]) -> None:
        # Code here
        rows = len(grid)
        cols = len(grid[0])

        visited = [[0] * cols for _ in range(rows)]

        queue = deque()

        for r in range(rows):
            for c in range(cols):
                if r == 0 or r == rows-1 or c == 0 or c == cols-1:
                    if grid[r][c] == 'O':
                        queue.append((r, c))
                        visited[r][c] = 1

        while len(queue) != 0:

            for _ in range(len(queue)):
                i, j = queue.popleft()

                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    new_i, new_j = i + dx, j + dy

                    if new_i < 0 or new_i >= rows or new_j < 0 or new_j >= cols: # out of index
                        continue 

                    elif grid[new_i][new_j] == 'X' or visited[new_i][new_j] == 1:
                        continue

                    else:
                        visited[new_i][new_j] = 1
                        queue.append((new_i, new_j))

        for r in range(rows):
            for c in range(cols):
                if visited[r][c] == 0:
                    grid[r][c] = 'X'
                    

# SAME AS LEETCODE 130




























