class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = set()
        path, path_sum = [], 0
        n = len(candidates)
        candidates.sort()

        def dfs(i):
            nonlocal path_sum
            j = i
            while j < n:
                while j > i  and j < n - 1 and candidates[j] == candidates[j - 1]:
                    j += 1
                if path_sum + candidates[j] < target:
                    path.append(candidates[j])
                    path_sum += candidates[j]
                    dfs(j + 1)
                    path.pop()
                    path_sum -= candidates[j]
                    j += 1
                elif path_sum + candidates[j] == target:
                    path.append(candidates[j])
                    res.add(tuple(x for x in path))
                    path.pop()
                    return
                else:
                    return

        dfs(0)
        return [list(t) for t in res]