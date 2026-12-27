class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        n = len(nums)

        def dfs(pos):
            res.append([x for x in path])
            for i in range(pos, n):
                path.append(nums[i])
                dfs(i + 1)
                path.pop()

        dfs(0)
        return res