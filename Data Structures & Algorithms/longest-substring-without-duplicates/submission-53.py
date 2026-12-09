class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        left = 0
        max_size = 1
        chars = {
            s[left] : 0
            }
        for right in range(1, len(s)):
            if s[right] not in chars.keys():
                chars[s[right]] = 0
            else:
                while left < right:
                    if s[left] == s[right]:
                        chars.pop(s[left])
                        chars[s[right]] = 0
                        left += 1
                        break
                    else:
                        chars.pop(s[left])
                        left += 1
            max_size = max(max_size, len(chars))
        return max_size

