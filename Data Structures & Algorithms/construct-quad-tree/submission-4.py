"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def dfs(r, c, size):
            if size == 1:
                return Node(bool(grid[r][c]), True)
            half = size // 2
            tl = dfs(r, c, half)
            tr = dfs(r, c + half, half)
            bl = dfs(r + half, c, half)
            br = dfs(r + half, c + half, half)
            if tl.isLeaf and tr.isLeaf and bl.isLeaf and br.isLeaf:
                if tl.val == tr.val and tr.val == bl.val and bl.val == br.val:
                    return Node(bool(grid[r][c]), True)
            return Node(bool(grid[r][c]), False, tl, tr, bl, br)
        return dfs(0, 0, len(grid))