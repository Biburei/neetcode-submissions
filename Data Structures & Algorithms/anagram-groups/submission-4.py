class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        for i in range(len(strs)):
            sorted_str = "".join(sorted(strs[i]))
            if sorted_str in anagrams.keys():
                anagrams[sorted_str].append(strs[i])
            else:
                anagrams[sorted_str] = [strs[i]]
        return list(anagrams.values())