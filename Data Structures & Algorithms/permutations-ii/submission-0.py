class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = set()
        path = []
        nums = sorted(nums)

        def dfs(pool):
            if not pool:
                res.add(tuple(path))
            for i, x in enumerate(pool):
                path.append(x)
                copy = list(pool)
                del copy[i]
                dfs(copy)
                path.pop()
        
        dfs(nums)
        return [list(items) for items in res]