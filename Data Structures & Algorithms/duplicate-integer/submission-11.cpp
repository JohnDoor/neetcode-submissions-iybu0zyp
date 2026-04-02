class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> set_nums;
        for(int num: nums){
            if(set_nums.count(num)>0){
                return true;
                }
            set_nums.insert(num);
        }
        return false;
    }
};
