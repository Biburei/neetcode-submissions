class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        assert (nums != None)
        seen = {}
        for i in range(0, len(nums)):
            needed = target - nums[i]
            if needed in seen:
                return [seen[needed], i]
            seen[nums[i]] = i
