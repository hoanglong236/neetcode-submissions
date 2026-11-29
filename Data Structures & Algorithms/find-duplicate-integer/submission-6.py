class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        starter = nums[0]
        slow, fast = starter, starter
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        slow = starter
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow