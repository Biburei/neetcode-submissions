class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = 0
        max_sequence = 0
        reps = 0
        for right in range(len(nums)):
            if (nums[right] == 0):
                reps += 1
            while reps > k:
                if nums[left] == 0:
                    reps -= 1
                left += 1
            max_sequence = max(max_sequence, right - left + 1)
        return max_sequence