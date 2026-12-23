from itertools import combinations_with_replacement

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums = sorted(nums)
        n = len(nums)
        res = []
        path = []
        path_sum = 0

        def dfs(i):
            nonlocal path_sum
            if sum(path) == target:
                res.append([x for x in path])
            for j in range(i, n):
                if path_sum + nums[j] > target:
                    break
                path.append(nums[j])
                path_sum += nums[j]
                dfs(j)
                path.pop()
                path_sum -= nums[j]
            
        dfs(0)
        return res