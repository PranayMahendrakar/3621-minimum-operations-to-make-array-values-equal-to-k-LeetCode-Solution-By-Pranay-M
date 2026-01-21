class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        # If any element is less than k, impossible
        if any(num < k for num in nums):
            return -1
        
        # Count distinct values greater than k
        distinct_greater = len(set(num for num in nums if num > k))
        
        return distinct_greater