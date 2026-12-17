class Solution:
    def smallestUniqueSubarray(self, nums: list[int]) -> int:
        if not nums:
            return 0

        transitions = [{}]
        link = [-1]
        max_len = [0]
        last = 0

        for x in nums:
            cur = len(link)
            transitions.append({})
            link.append(0)
            max_len.append(max_len[last] + 1)

            p = last
            while p != -1 and x not in transitions[p]:
                transitions[p][x] = cur
                p = link[p]

            if p != -1:
                q = transitions[p][x]
                if max_len[p] + 1 == max_len[q]:
                    link[cur] = q
                else:
                    clone = len(link)
                    transitions.append(transitions[q].copy())
                    link.append(link[q])
                    max_len.append(max_len[p] + 1)

                    while p != -1 and transitions[p].get(x) == q:
                        transitions[p][x] = clone
                        p = link[p]
                    link[q] = link[cur] = clone

            last = cur

        has_child = [False] * len(link)
        for v in range(1, len(link)):
            has_child[link[v]] = True

        return min(
            max_len[link[v]] + 1
            for v in range(1, len(link))
            if not has_child[v]
        )