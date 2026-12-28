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
        nodes = {}
        queue = deque()
        # visited = set()
        queue.append(node)
        # nodes[node.val] = Node(node.val)
        # visited.add(node)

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
        
        nodes = {}
        queue = deque()
        queue.append(node)
        nodes[node.val] = Node(node.val)

        while queue:
            n = queue.popleft()

            for neighbor in n.neighbors:
                if neighbor.val not in nodes:
                    queue.append(neighbor)
                    nodes[neighbor.val] = Node(neighbor.val)
                nodes[n.val].neighbors.append(nodes[neighbor.val])
        
        return nodes[node.val]
