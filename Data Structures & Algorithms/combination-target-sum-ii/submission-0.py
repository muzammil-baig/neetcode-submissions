class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()
        def getAll(nums, ans, i, target):
            if target == 0:
                res.append(ans[:])
                return

            if i == len(nums) or target < 0:
                return

            # Include
            ans.append(nums[i])
            getAll(nums, ans, i + 1, target - nums[i])

            # Backtrack
            ans.pop()
            while i+1 < len(nums) and nums[i] == nums[i+1]:
                i += 1

            # Exclude
            getAll(nums, ans, i + 1, target)

        getAll(nums, [], 0, target)
        return res
