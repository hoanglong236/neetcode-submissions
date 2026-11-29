# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        root = TreeNode()
        inorder_indices = {v: i for i, v in enumerate(inorder)}
        stack = [(0, len(inorder) - 1, root)]
        for val in preorder:
            lo, hi, node = stack.pop()
            node.val = val
            mid = inorder_indices[val]
            if mid < hi:
                node.right = TreeNode()
                stack.append((mid + 1, hi, node.right))
            if lo < mid:
                node.left = TreeNode()
                stack.append((lo, mid - 1, node.left))
        return root