class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []

        def dfs(pool):
            if len(pool) == 0:
                res.append([x for x in path])
            for num in pool:
                path.append(num)
                dfs([x for x in pool if x != num])
                path.pop()

        dfs(nums)
        return res