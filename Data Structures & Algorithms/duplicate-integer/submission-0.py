class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash=dict.fromkeys(nums,0)
        for e in nums:
            hash[e]+=1
        if any(v>1 for v in hash.values()):
            return True
        else:
            return False