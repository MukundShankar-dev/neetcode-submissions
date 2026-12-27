# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        def height(root, maxDiam):
            if not root:
                return [0, 0]
            leftHeight, rMax = height(root.left, maxDiam)
            rightHeight, lMax = height(root.right, maxDiam)
            maxDiam = max(maxDiam, lMax, rMax)
            return [1 + max(leftHeight, rightHeight), max(maxDiam, rightHeight + leftHeight)]
        
        return height(root, 0)[1]
