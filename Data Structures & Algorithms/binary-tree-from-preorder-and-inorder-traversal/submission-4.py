# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_indices = {v: i for i, v in enumerate(inorder)}
        preorder_idx = 0
        def dfs(inorder_left_idx, inorder_right_idx):
            if inorder_left_idx > inorder_right_idx:
                return None

            nonlocal preorder_idx
            node = TreeNode(preorder[preorder_idx])
            preorder_idx += 1

            inorder_idx = inorder_indices[node.val]
            node.left = dfs(inorder_left_idx, inorder_idx - 1)
            node.right = dfs(inorder_idx + 1, inorder_right_idx)
            return node
        return dfs(0, len(inorder) - 1)