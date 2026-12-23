class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums = sorted(nums)
        n = len(nums)
        path, path_sum = [], 0

        def dfs(i):
            nonlocal path_sum
            if path_sum == target:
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