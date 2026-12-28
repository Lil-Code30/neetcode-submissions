
class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> seen;

        for(int num : nums){
            if(seen.count(num)){
                return true;
            }
            seen.insert(num);
        }

        return false;
    }
};

/**
for this solution, we first need to sort the
the array before checking one with the neighbor
sort(nums.begin(), nums.end());
for(int i{0}; i < nums.size() - 1 ; i++){
            if(nums[i] == nums[i+1]){
                return true;
            }  
        }

        return false;
*/