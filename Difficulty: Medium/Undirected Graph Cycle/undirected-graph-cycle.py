class Solution:
    def isCycle(self, adj: list) -> bool:
        V = len(adj)
        visited = [0] * V

        def dfs(node, parent):
            visited[node] = 1

            for neighbour in adj[node]:
                if not visited[neighbour]:
                    if dfs(neighbour, node):
                        return True

                elif neighbour != parent:
                    return True

            return False

        # Connected components
        for i in range(V):
            if not visited[i]:
                if dfs(i, -1):
                    return True

        return False
        
#Optimal (DFS + Parent Tracking)

#Start DFS from every unvisited component
#Mark current node as visited
#Unvisited neighbor? → recursively explore it
#Visited neighbor != parent? → cycle detected
#Parent check avoids detecting the reverse edge
#No cycle found in any component → False

#TC → O(V + E)
#SC → O(V)  (visited + recursion stack)