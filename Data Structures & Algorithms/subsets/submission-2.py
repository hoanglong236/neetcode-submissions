class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)
        copy = []

        def dfs(i):
            res.append([x for x in copy])
            for j in range(i, n):
                copy.append(nums[j])
                dfs(j + 1)
                copy.pop()

        dfs(0)
        return res