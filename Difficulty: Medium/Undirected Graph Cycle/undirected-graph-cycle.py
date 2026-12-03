from collections import deque
class Solution:
	def isCycle(self, adj: list) -> bool:
		# Code here
		V = len(adj) #no. of Vertex

        visited = [0] * V
        
        
        for i in range(0, V): # this is for connected components
            
            if visited[i] == 1:
                continue
	
    	    queue = deque()
    	    queue.append((i, -1)) # (node, parent) # taking 0 based
    	    visited[i] = 1
    	    
    	    while len(queue) != 0:
    	        node, parent = queue.popleft()
    	        for adjNode in adj[node]:
    	            if visited[adjNode] == 0:
    	                visited[adjNode] = 1
    	                queue.append((adjNode, node))
    	            else:
    	                if adjNode != parent:
    	                    return True
    	    
        return False

#Optimal (BFS + Parent Tracking)

#Check every unvisited component
#Start BFS with (node, parent)
#Unvisited neighbor? → mark visited and add to queue
#Visited neighbor != parent? → cycle detected
#Parent check avoids treating the reverse edge as a cycle
#No cycle found in any component → False

#TC → O(V + E)
#SC → O(V)
	        