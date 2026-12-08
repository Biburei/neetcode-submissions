class Solution:
    def isValid(self, s: str) -> bool:
        closing = [')', '}', ']']
        opening = ['(', '{', '[']
        matching = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }
        stack = []
        for i in range(len(s)):
            print(i)
            if s[i] in opening:
                stack.append(s[i])
            else:
                #print('a')
                match = matching.get(s[i])
                if not stack:
                    return False
                if match == stack[-1]:
                    stack.remove(matching[s[i]])
                else:
                    return False
        return (True if not stack else False )