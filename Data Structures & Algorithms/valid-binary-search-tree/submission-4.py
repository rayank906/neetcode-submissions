# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        res = []
        def inorder(root):
            if not root:
                return True
            if not inorder(root.left):
                return False
            if res and root.val <= res[-1]:
                return False
            res.append(root.val)
            if not inorder(root.right):
                return False
            return True
        if not inorder(root):
            return False
        return True
        

        