"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return
        
        edges = {}
        queue = deque()
        visited = set()
        queue.append(node)
        visited.add(node)

        while queue:
            n = queue.popleft()
            edges[n.val] = []

            for neighbor in n.neighbors:
                edges[n.val].append(neighbor)
                if neighbor not in visited:
                    queue.append(neighbor)
                    visited.add(neighbor)
        
        nodes = {}
        for val in edges:
            nodes[val] = Node(val)
        
        for val in edges:
            for neighbor in edges[val]:
                nodes[val].neighbors.append(nodes[neighbor.val])
        
        return nodes[node.val]