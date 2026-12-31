# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Need to compare both tree node's left and right value recursively
        self.isSame = True
        node1Array = []
        node2Array = []

        def nodeValues(node, arr):
            if not node:
                arr.append(None)
                return
 
            arr.append(node.val)

            nodeValues(node.left, arr)
            nodeValues(node.right, arr)
        
        nodeValues(p, node1Array)
        nodeValues(q, node2Array)

        if node1Array != node2Array:
            self.isSame = False
        
        return self.isSame


        