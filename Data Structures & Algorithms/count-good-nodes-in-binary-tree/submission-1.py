# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def helper(root, maxSoFar):
            if not root:
                return 0
            
            left = helper(root.left, max(root.val, maxSoFar))
            right = helper(root.right, max(root.val, maxSoFar))
            children = left + right

            if root.val >= maxSoFar:
                return 1 + children
            else:
                return children
            
        return helper(root, root.val)