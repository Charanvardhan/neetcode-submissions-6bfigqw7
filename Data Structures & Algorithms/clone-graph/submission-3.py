"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        
        visited = dict()
        
        def dfs(n):
            if n in visited:
                return visited[n]
            
            new = Node(n.val)
            visited[n] = new
            for i in n.neighbors:
                new.neighbors.append(dfs(i))
            
            return new
                

        return dfs(node)
        
        