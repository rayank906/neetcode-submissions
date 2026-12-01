class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
            - sort input arr
            - while i < size of nums
            - set l, r to i+1, end, target to -nums[i]
            - while l < r:
            - if l, r sum to target, add triplet to res
            - update l, r and skip duplicate
            - return res
        """
        res = []
        nums.sort()
        print(nums)
        for i in range(len(nums)):
            l, r, target = i + 1, len(nums) - 1, -nums[i]
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            while l < r:
                total = nums[l] + nums[r]
                if total == target:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while r > 0 and (nums[r] == nums[r + 1]):
                        r -= 1
                elif total > target:
                    r -= 1
                    while r > 0 and (nums[r] == nums[r + 1]):
                        r -= 1
                else:
                    l += 1
                    while l < len(nums) and (nums[l] == nums[l - 1]):
                        l += 1
        return res
        