
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def getAll(nums, ans, i, target):
            if target == 0:
                res.append(ans[:])
                return

            if i == len(nums) or target < 0:
                return

            # Include
            ans.append(nums[i])
            getAll(nums, ans, i, target - nums[i])

            # Backtrack
            ans.pop()

            # Exclude
            getAll(nums, ans, i + 1, target)

        getAll(nums, [], 0, target)
        return res
