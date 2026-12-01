class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combs = []
        def helper(i, subset, total):
            if total == target:
                combs.append(subset.copy())
                return
            if i >= len(nums) or total >= target:
                return

            subset.append(nums[i])
            total += nums[i]
            helper(i, subset, total)

            subset.pop()
            total -= nums[i]
            helper(i + 1, subset, total)
        helper(0, [], 0)
        return combs
                    
        