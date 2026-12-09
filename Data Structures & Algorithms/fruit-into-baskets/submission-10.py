class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        if (len(fruits) == 1):
            return 1
        left = 0
        right = 1
        fruit = 0
        max_fruits = 0
        while right < len(fruits):
            l_fruit = fruits[left]
            fruit = 1
            while (l_fruit == fruits[right]):
                right += 1
                fruit += 1
                if right >= len(fruits):
                    return max(max_fruits, fruit)
            r_fruit = fruits[right]
            if (right + 1) < len(fruits):
                right += 1
                fruit += 1
                while fruits[right] == l_fruit or fruits[right] == r_fruit:
                    right += 1
                    fruit += 1
                    if right >= len(fruits):
                        break
            left += 1
            right = left + 1
            max_fruits = max(max_fruits, fruit)
            fruit = 0     
        return max_fruits