class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)
        
        def dfs(i, subset):
            nonlocal n
            res.append([x for x in subset])
            copy = [x for x in subset]
            for j in range(i, n):
                copy.append(nums[j])
                dfs(j + 1, copy)
                copy.pop()

        dfs(0, [])
        return res