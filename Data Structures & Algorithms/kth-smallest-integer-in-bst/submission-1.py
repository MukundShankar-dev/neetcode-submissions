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
        
        def dfs(root, res, target):
            if root.left:
                result = dfs(root.left, res, target)
                if result is not None:
                    return result
            
            res.append(root.val)
            if len(res) > target:
                return res[target]
            if root.right:
                result = dfs(root.right, res, target)
                if result is not None:
                    return result
            
            return
    
        return dfs(root, [], k - 1)
        # return lst[k]