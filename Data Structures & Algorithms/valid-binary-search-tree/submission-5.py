# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def helper(root, minN, maxN):
            if not root:
                return True
            if root.val <= minN or root.val >= maxN:
                return False
            isLeftValid = isRightValid = True
            if root.left:
                # if root.left.val >= minN:
                #     return False
                isLeftValid = helper(root.left, minN, root.val)
            if root.right:
                # if root.right.val <= maxN:
                    # return False
                isRightValid = helper(root.right, root.val, maxN)
            return isRightValid and isLeftValid
        
        return helper(root, float('-inf'), float('inf'))
