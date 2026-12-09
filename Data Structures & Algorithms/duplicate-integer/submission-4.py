class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        v=[]
        for i in nums:
            if i not in v:
                v.append(i)
            else:
                return True
        return False