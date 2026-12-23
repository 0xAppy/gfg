class Solution:
    def dfs(self, r, c, base_r, base_c, shape, visited, rows, cols, grid):
        visited[r][c] = 1
        shape.append((r-base_r, c-base_c))
        
        for x, y in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
            new_i, new_j = r+x, c+y
            
            if new_i<0 or new_j<0 or new_i>=rows or new_j>=cols:
                continue
            
            if grid[new_i][new_j] == "W":
                continue
            
            if visited[new_i][new_j] == 1:
                continue
            
            self.dfs(new_i, new_j, base_r, base_c, shape, visited, rows, cols, grid)

    def distinctIslands(self, grid):
        # code here
        rows = len(grid)
        cols = len(grid[0])
        
        visited = [[0] * cols for _ in range(rows)]
        
        unique_islands = set()
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "L" and visited[r][c] == 0:
                    shape = []
                    self.dfs(r, c, r, c, shape, visited, rows, cols, grid)
                    unique_islands.add(tuple(shape))
                
        return len(unique_islands)

#Optimal (DFS + Relative Coordinates + HashSet)

#Traverse every cell to find unvisited land ('L')
#Start DFS when a new island is found
#Store coordinates relative to the island's starting cell
#Explore all 4 directions to capture the complete island
#Convert shape list into a tuple → hashable representation
#Add shape to set → automatically removes duplicate islands
#Return the number of unique shapes

#TC → O(rows × cols)
#SC → O(rows × cols)  (visited + recursion stack + set)
        
        
        