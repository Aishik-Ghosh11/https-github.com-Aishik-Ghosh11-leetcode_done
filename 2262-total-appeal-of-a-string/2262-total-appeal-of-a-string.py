import numpy as np


class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        idx_dict = {}
        for i , c in enumerate(s):
            if c not in idx_dict:
                idx_dict[c] = [i]
            else:
                idx_dict[c].append(i)
        
        csum = 0
        for c in idx_dict:
            arr = np.diff([-1] + idx_dict[c] + [len(s)])
            csum += np.sum(arr * (arr - 1))
        print(idx_dict)
        return int((len(s) * (len(s) + 1) * len(idx_dict) - int(csum))//2)