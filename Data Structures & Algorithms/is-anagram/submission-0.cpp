class Solution {
public:
    bool isAnagram(string s, string t) {
        if (s.size()!=t.size() ) return false;

        unordered_map<char, int> words_count;

        for(char c : s){
            words_count[c]++;
        }
        for (char c : t) {
            if (words_count.find(c) != words_count.end() and words_count[c]>0) {
                words_count[c]--;
            } else {
                 return false;
            }
        }
        return true;
    }
};
