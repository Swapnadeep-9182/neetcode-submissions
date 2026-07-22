import itertools
import operator 
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [1] + list(itertools.accumulate(nums[:-1], operator.mul))
        right = [1] + list(itertools.accumulate(nums[:0:-1], operator.mul))
        right = right[::-1]
        return [l*r for l,r in zip(left,right)]