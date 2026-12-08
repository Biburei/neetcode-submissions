class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        set_num1 = set(nums1)
        set_num2 = set(nums2)
        merged = []
        for num in set_num1:
            if num in set_num2:
                merged.append(num)
        return merged