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
                max_left, exclude_left = dfs(node.left)
                include += exclude_left
                exclude += max_left
            if node.right:
                max_right, exclude_right = dfs(node.right)
                include += exclude_right
                exclude += max_right
            return (max(include, exclude), exclude)

        if root:
            return dfs(root)[0]
        return 0