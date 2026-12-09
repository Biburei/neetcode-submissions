class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0 for i in range(len(temperatures))]
        stack = []
        for i in range(len(temperatures)):
            if not stack:
                stack.append(i)
            elif temperatures[i] > temperatures[stack[-1]]:
                while (temperatures[i] > temperatures[stack[-1]]) :
                    index = stack.pop(-1)
                    result[index] = i - index
                    if not stack:
                        break
                stack.append(i)
            else:
                stack.append(i)
        return result