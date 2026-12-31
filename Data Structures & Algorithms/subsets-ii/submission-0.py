class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = set()
        path = []
        n = len(nums)

        def dfs(start):
            res.add(tuple(sorted(path)))
            for i in range(start, n):
                path.append(nums[i])
                dfs(i + 1)
                path.pop()

        dfs(0)
        return list(list(combo) for combo in res)