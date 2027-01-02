# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        
        def pre_order(root, leaf):
            if not root:
                return
            
            if not root.left and not root.right:
                leaf.append(root)
                
            pre_order(root.left, leaf)
            pre_order(root.right, leaf)
        
        leaf1, leaf2 = [], []

        pre_order(root1, leaf1)
        pre_order(root2, leaf2)

        if len(leaf1) != len(leaf2):
            return False
            
        for node1, node2 in zip(leaf1, leaf2):
            if node1.val != node2.val:
                return False
        
        return True
                
