class Solution {
    struct Line {
        long long slope;
        long long intercept;

        long long value(long long x) const {
            return slope * x + intercept;
        }
    };

    bool redundant(const Line& a, const Line& b, const Line& c) {
        return (__int128)(b.intercept - a.intercept) * (b.slope - c.slope) >=
               (__int128)(c.intercept - b.intercept) * (a.slope - b.slope);
    }

public:
    long long minimumCost(std::vector<int>& nums, std::vector<int>& cost, int k) {
        long long totalCost = 0;
        for (int c : cost) {
            totalCost += c;
        }

        std::vector<Line> hull;
        hull.reserve(nums.size() + 1);
        hull.push_back({0, static_cast<long long>(k) * totalCost});

        size_t head = 0;
        long long prefixNums = 0;
        long long prefixCost = 0;
        long long dp = 0;

        for (size_t i = 0; i < nums.size(); ++i) {
            prefixNums += nums[i];
            prefixCost += cost[i];

            while (head + 1 < hull.size() &&
                   hull[head + 1].value(prefixNums) <= hull[head].value(prefixNums)) {
                ++head;
            }

            dp = prefixNums * prefixCost + hull[head].value(prefixNums);

            Line next = {
                -prefixCost,
                dp + static_cast<long long>(k) * (totalCost - prefixCost)
            };

            while (hull.size() >= head + 2 &&
                   redundant(hull[hull.size() - 2], hull.back(), next)) {
                hull.pop_back();
            }
            hull.push_back(next);
        }

        return dp;
    }
};