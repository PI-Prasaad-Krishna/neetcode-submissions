class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}
        for i in strs:
            i1="".join(sorted(i))
            if i1 in d:
                d[i1].append(i)
            else:
                d[i1]=[i]
        return list(d.values())