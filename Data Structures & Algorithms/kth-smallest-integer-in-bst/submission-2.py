# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        if not root:
            return
        
        def dfs(root, idx, target):
            if root.left:
                result = dfs(root.left, idx, target)
                if result is not None:
                    return result
            
            if idx[0] == target:
                return root.val
            idx[0] += 1
            
            if root.right:
                result = dfs(root.right, idx, target)
                if result is not None:
                    return result
            
            return
    
        return dfs(root, [0], k - 1)
        # return lst[k]