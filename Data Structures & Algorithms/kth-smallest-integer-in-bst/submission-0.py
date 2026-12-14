# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.a = []
        self.inorder(root)
        return self.a[k-1]

    

    def inorder(self, root: Optional[TreeNode]) -> None:
        if not root:
            return 
        self.inorder(root.left)
        self.a.append(root.val)
        self.inorder(root.right)