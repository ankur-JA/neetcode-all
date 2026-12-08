# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        self.sortedList = []
        self.inorder(root)
        return self.sortedList

    def inorder(self, root: Optional[TreeNode]) -> None:
        if not root:
            return
        self.inorder(root.left)
        self.sortedList.append(root.val)
        self.inorder(root.right)