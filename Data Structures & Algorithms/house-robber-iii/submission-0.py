# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            include, exclude = node.val, 0
            if node.left:
                include_left, exclude_left = dfs(node.left)
                include += exclude_left
                exclude += max(include_left, exclude_left)
            if node.right:
                include_right, exclude_right = dfs(node.right)
                include += exclude_right
                exclude += max(include_right, exclude_right)
            return (include, exclude)

        include_root, exclude_root = 0, 0
        if root:
            include_root, exclude_root = dfs(root)
        return max(include_root, exclude_root)