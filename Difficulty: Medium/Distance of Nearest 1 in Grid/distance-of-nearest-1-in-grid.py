from copy import deepcopy
from collections import deque

class Solution:
    def nearest(self, grid):
        # code here

        rows = len(grid)
        cols = len(grid[0])

        grid_copy = [[0] * cols for _ in range(rows)]
        visited = [[0] * cols for _ in range(rows)]

        queue = deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    queue.append(((r, c), 0))
                    visited[r][c] = 1
                    
                    
        while len(queue) != 0:
            
            for _ in range(len(queue)):
                (node, dist) = queue.popleft()
                i, j = node
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    new_i, new_j = i + dx, j + dy
                
                    if new_i < 0 or new_i >= rows or new_j < 0 or new_j >= cols: # out of index
                        continue
                    
                    if visited[new_i][new_j] == 1:
                        continue
                    
                    # here we will left with zeros
                    queue.append(((new_i, new_j), dist + 1))
                    visited[new_i][new_j] = 1
                    grid_copy[new_i][new_j] = dist + 1
                
        return grid_copy
        
#Optimal (Multi-source BFS)

#Add all cells containing 1 to the queue initially
#Each source starts with distance 0
#BFS expands in 4 directions level by level
#Unvisited neighbor? → assign dist + 1
#Mark visited immediately → avoid duplicate processing
#First time a cell is reached = shortest distance to 1
#Store distances in grid_copy

#TC → O(rows × cols)
#SC → O(rows × cols)  (queue + visited + grid_copy)
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        