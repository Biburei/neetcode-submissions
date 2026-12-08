class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        triplets = []
        for i in range(0, len(nums) - 1):
            if nums[i] > 0 and nums[i] == nums[i - 1]:
                continue
            left = i + 1
            right = len(nums) - 1
            while left < right:
                total = nums[i] + nums[right] + nums[left]
                if total > 0:
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    triplet = [nums[i], nums[left], nums[right]]
                    if triplet not in triplets:
                        triplets.append(triplet)
                    right -= 1
        return triplets

                
            

          