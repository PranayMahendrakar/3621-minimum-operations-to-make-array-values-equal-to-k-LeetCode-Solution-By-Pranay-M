class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        # If any element is less than k, it's impossible
        if min(nums) < k:
            return -1
        
        # Count distinct values greater than k
        distinct_values = set()
        for num in nums:
            if num > k:
                distinct_values.add(num)
        
        # We need one operation per distinct value > k
        return len(distinct_values)