class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        def getAll(start, ans):
            if len(ans) == k:
                res.append(ans[:])
                return

            for i in range(start, n + 1):
                ans.append(i)
                getAll(i + 1, ans)
                ans.pop()

        getAll(1, [])
        return res

                