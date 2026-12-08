class Solution {
public:
    double findMaxAverage(vector<int>& nums, int k) {
        
        double sum = 0;
        int n = nums.size();

        //Calculate sum of first k elements
        for(int i = 0; i<k; i++)
        {
            sum += nums[i];
        }

        double maxSum = sum;

        //Sliding Window
        for(int i = k; i<n; i++)
        {
            sum += nums[i]; // Add new element
            sum -= nums[i-k]; //remove old element
            maxSum = max(maxSum, sum);
        }

        return maxSum/k;


    }
};