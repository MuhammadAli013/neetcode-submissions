# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.s = set()
        def height(root):
            if root is None:
                return -1
            left_h = height(root.left)
            right_h = height(root.right)
            if abs(left_h-right_h)>1:
                self.s.add(False)
            return 1 + max(left_h , right_h)

        _ = height(root)
        if False in self.s:
            return False
        else:
            return True