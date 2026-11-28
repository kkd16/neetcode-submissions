# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def evaluateTree(self, root: Optional[TreeNode]) -> bool:

        def eval(curr):

            if curr.val == 0:
                return False

            if curr.val == 1:
                return True

            if curr.val == 2:
                return eval(curr.left) or eval(curr.right)

            if curr.val == 3:
                return eval(curr.left) and eval(curr.right)

        return eval(root)
        