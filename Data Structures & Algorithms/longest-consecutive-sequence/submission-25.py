class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_streak = 0
        sequence_start = 0
        num_set = set()

        for i in range(0, len(nums)):
                num_set.add(nums[i])
        
        for i in range(0, len(nums)):
            if ((nums[i]-1) not in num_set):
                streak = 1
                while True:
                    if ((nums[i] + streak) in num_set):
                        streak += 1
                    else:
                        break
                max_streak = max(max_streak, streak)
        return max_streak