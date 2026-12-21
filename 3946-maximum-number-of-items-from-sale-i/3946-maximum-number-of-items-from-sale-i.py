import numpy as np


class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:
        if not items or budget < 0:
            return 0

        factors, prices = zip(*items)
        min_p = min(prices)
        if min_p > budget:
            return 0

        freq = np.bincount(factors)
        max_f = len(freq) - 1

        values = [0] * (max_f + 1)
        for f in range(1, max_f + 1):
            if freq[f]:
                values[f] = int(freq[f::f].sum())

        dp = np.arange(budget + 1, dtype=np.int64) // min_p

        for f, p in items:
            if p > budget:
                continue

            v = values[f]
            if v <= p // min_p:
                continue

            dp[p:] = np.maximum(dp[p:], dp[:-p] + v)

        return int(dp[budget])