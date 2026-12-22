class Solution {
public:
    int minDeletion(string s, int k) {
        int n = s.size();
        int ans;
        unordered_map<char, int> freq;
        for (char ch: s) {
            freq[ch]++;
        }
        if (freq.size() <= k) {
            ans = 0;
        }
        vector<int> count;
        for (auto i: freq) {
            count.push_back(i.second);
        }
        sort(count.begin() , count.end());
        int a = count.size() - k;
        for (int i = 0; i < a; i++) {
            ans += count[i];
        }
        return ans;
    }
};