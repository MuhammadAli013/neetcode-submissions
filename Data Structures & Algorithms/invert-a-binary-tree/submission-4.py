# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # Recursive
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return root
        root.left, root.right = root.right , root.left
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root

    # Iterative
    # def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
    #     if root is None:
    #         return root
    #     stack = [root]
    #     while len(stack)!=0:
    #         cur = stack.pop()
    #         cur.left,cur.right = cur.right, cur.left
    #         if cur.left:
    #             stack.append(cur.left)
    #         if cur.right:
    #             stack.append(cur.right)
    #     return root 