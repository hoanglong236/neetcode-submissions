class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        path = []

        def dfs(start):
            remaining = k - len(path)
            if remaining == 0:
                res.append(path[:])
                return
            for i in range(start, n + 2 - remaining):
                path.append(i)
                dfs(i + 1)
                path.pop()

        dfs(1)
        return res