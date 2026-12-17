class Solution {
public:
    vector<int> countBits(int n) {

    /*
        Another approach using DP:
        for (int i = 1; i <= n; i++) {
            ans[i] = ans[i & (i - 1)] + 1;
        }

        2nd approach:
        for (int i = 1; i <= n; i++) {
            ans[i] = ans[i / 2] + (i % 2);
        }
    */


        vector<int> count(n+1, 0);

        for(int i =0; i<=n; i++)
        {
            int num = i;
            while(num != 0)
            {
                num = num & (num-1);
                count[i]++;
            }
        }

        return count;
        
    }
};