class Solution {
public:
    string replaceDigits(string s) {
        string temp = "";
        for (int i = 0; i < s.length(); i++) {
            char ch = s[i];
            if (ch >= '0' && ch <= '9') {
                char nxt = s[i-1] + s[i] - '0';
                temp.push_back(nxt);
            } else {
                temp.push_back(s[i]);
            }
        }
        return temp;
    }
};