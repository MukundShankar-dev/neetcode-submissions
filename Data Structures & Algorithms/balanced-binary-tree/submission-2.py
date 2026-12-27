# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def helper(node):
            if not node:
                return 0, True

            lh, lb = helper(node.left)
            if not lb:
                return 0, False

            rh, rb = helper(node.right)
            if not rb:
                return 0, False

            return 1 + max(lh, rh), abs(lh - rh) <= 1

        return helper(root)[1]
        # if not root:
        #     return True

        # def helper(root, isBalanced):
        #     if not root:
        #         return [0, True]
        #     if not isBalanced:
        #         return [0, False]   # height doesn't matter if false
        #     left = helper(root.left, isBalanced)
        #     right = helper(root.right, isBalanced)
        #     return [1 + max(left[0], right[0]), left[1] and right[1] and abs(left[0] - right[0]) <= 1]
        
        # return helper(root, True)[1]
