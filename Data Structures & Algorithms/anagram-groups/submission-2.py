class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        for i in range(len(strs)):
            sorted_str = "".join(sorted(strs[i]))
            anagrams[sorted_str].append(strs[i])
        return list(anagrams.values())