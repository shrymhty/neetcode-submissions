class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        res = []

        for i in range(len(strs)):
            key = "".join(sorted(strs[i]))
            anagrams[key].append(strs[i])
        
        for k, v in anagrams.items():
            res.append(v)
        
        return res