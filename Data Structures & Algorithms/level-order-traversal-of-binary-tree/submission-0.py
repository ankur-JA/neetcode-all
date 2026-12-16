# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue = deque()
        left_right = []

        if root:
            queue.append(root)

        
        while len(queue) > 0:
            a = []
            for i in range(len(queue)):
                curr = queue.popleft()
                a.append(curr.val)
                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)
            
            left_right.append(a)

        return left_right