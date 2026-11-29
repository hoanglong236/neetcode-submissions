# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        root = TreeNode(preorder[0])
        stack = [root]
        j = 0
        for i in range(1, len(preorder)):
            node = TreeNode(preorder[i])
            last_popped = None
            while stack and stack[-1].val == inorder[j]:
                last_popped = stack.pop()
                j += 1
            if last_popped:
                last_popped.right = node
            else:
                stack[-1].left = node
            stack.append(node)
        return root