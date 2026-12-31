# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        self.found = False
        subRootVal = subRoot.val

        def sameTree(root1, root2):
            if not root1 and not root2:
                return
            if not root1 or not root2:
                self.isMatch = False
                return
            if root1.val != root2.val:
                self.isMatch = False
                return

            sameTree(root1.left, root2.left)
            sameTree(root1.right, root2.right)
            
        def traverseTree(node, value) -> Optional[TreeNode]:
            if not node:
                return

            if node.val == value :
                self.isMatch = True
                sameTree(node, subRoot)
                if self.isMatch:
                    self.found = True
            
            traverseTree(node.left, value)
            traverseTree(node.right, value)
            
        traverseTree(root, subRootVal)
        return self.found

        