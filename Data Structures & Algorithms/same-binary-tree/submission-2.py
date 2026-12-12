# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # same = True
        # stackp = [p]
        # stackq = [q]
        # while stackp and stackq:
        #     curp = stackp.pop()
        #     curq = stackq.pop()
        #     if curp is None and curq is not None: 
        #         same = False
        #         break
        #     if curp is not None and curq is None: 
        #         same = False
        #         break
        #     if curp is None and curq is None:
        #         continue

        #     if curp.val != curq.val:
        #         same = False
        #         break
        #     if curp.left is None and curq.left is not None:
        #         same = False
        #         break
        #     if curp.left is not None and curq.left is None:
        #         same = False
        #         break
        #     if curp.right is None and curq.right is not None:
        #         same = False
        #         break
        #     if curp.right is not None and curq.right is None:
        #         same = False
        #         break

        #     if curp.left is None and curp.right is None:
        #         continue
        #     if curq.left is None and curq.right is None:
        #         continue
        #     stackp.append(curp.left)
        #     stackp.append(curp.right)
        #     stackq.append(curq.left)
        #     stackq.append(curq.right)
        # return same

        same = True
        stackp = [p]
        stackq = [q]
        while stackp and stackq:
            curp = stackp.pop()
            curq = stackq.pop()
            if curp is None and curq is None:
                continue
            if curp is None or curq is None or curp.val != curq.val:
                same = False
                break
            stackp.append(curp.left)
            stackp.append(curp.right)
            stackq.append(curq.left)
            stackq.append(curq.right)
        return same