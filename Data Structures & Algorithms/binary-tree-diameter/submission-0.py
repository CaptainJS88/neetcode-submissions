# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # Diamter is the sum of height of left subtree + right subtree
        if not root:
            return 0

        self.max_diameter = 0
        
        def height(node: Optional[TreeNode]) -> int:
            if not node:
                return 0
            
            left = height(node.left)
            right = height(node.right)

            self.max_diameter = max(self.max_diameter, left + right)

            return 1 + max(left, right)
        
        height(root)
        return self.max_diameter


            



       




        