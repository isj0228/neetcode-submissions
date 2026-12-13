class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        current_step = 0
        if len(cost) == 1:
            return cost[0]
        if len(cost) == 2:
            return min(cost[0], cost[1])
        fn = [0] * (len(cost) + 1)
        fn[0] = cost[0]
        fn[1] = cost[1]

        idx = 2
        def dp(fn, idx):
            if idx > len(cost):
                return
            if idx == len(cost):
                fn[idx] = min(fn[idx - 2], fn[idx - 1])
            else:
                fn[idx] = min(fn[idx - 2], fn[idx - 1]) + cost[idx]
            dp(fn, idx + 1)
        
        dp(fn, 2)
        print(fn)
        return fn[len(cost)]
