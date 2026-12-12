# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.ans = 0
        def dfs_for_height(root):
            if root is None:
                return -1
            left_h = dfs_for_height(root.left)
            right_h = dfs_for_height(root.right)
            height = 1 + max(left_h,right_h)
            diameter_here = left_h + right_h + 2
            self.ans = max(diameter_here,self.ans)
            return height

        _ = dfs_for_height(root)
        return self.ans




        