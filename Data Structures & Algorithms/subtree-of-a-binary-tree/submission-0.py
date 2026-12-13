# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def is_same(p,q):
            same = True
            stackp = [p]
            stackq = [q]
            while stackp or stackq:
                curp = stackp.pop()
                curq = stackq.pop()
                # print(curp,curq)
                if curp is None and curq is None:
                    continue
                    same = True
                if curp is None or curq is None or curp.val!=curq.val:
                    same = False
                    break
                stackp.append(curp.left)
                stackp.append(curp.right)
                stackq.append(curq.left)
                stackq.append(curq.right) 
            return same
        tree = root
        subtree = subRoot
        stack = [tree]
        sub = False

        while stack:
            cur = stack.pop()

            if cur is None or subtree is None:
                continue
            if cur.val == subtree.val:
                if is_same(cur,subtree):
                    sub = True
            stack.append(cur.left)
            stack.append(cur.right)
        return sub