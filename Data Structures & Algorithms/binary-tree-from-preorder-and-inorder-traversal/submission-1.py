# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        index_map = {val: i for i, val in enumerate(inorder)}

        def helper(pre_start, in_start, in_end):
            if in_start > in_end:
                return None

            root = preorder[pre_start]
            mid = index_map[root]
            left_size = mid - in_start

            left_child = helper(pre_start + 1, in_start, mid - 1)
            right_child = helper(pre_start + left_size + 1, mid + 1, in_end)

            return TreeNode(root, left_child, right_child)

        return helper(0, 0, len(inorder) - 1)