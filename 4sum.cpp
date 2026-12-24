#include <iostream>
#include <vector>
#include <algorithm>

class Solution {
public:
    std::vector<std::vector<int>> fourSum(std::vector<int>& nums, int target) {
        std::vector<std::vector<int>> result;
        int n = nums.size();
        if(n < 4)
            return result;

        std::sort(nums.begin(), nums.end());
  
        for (int i = 0; i < n - 3; i++)
        {
            if (i > 0 && nums[i] == nums[i - 1])
            {
                continue;
            }
           for (int j = i + 1; j < n - 2; j++) 
           {
                if (j > i + 1 && nums[j] == nums[j - 1])
                {
                    continue;
                }
                int left=j+1;
                int right=n-1;
                while(left<right)
                {
                    long long sum = (long long)nums[i] + nums[j] + nums[left] + nums[right];
                    if(sum==target)
                    {
                        result.push_back({nums[i],nums[j],nums[left],nums[right]});
                        while(left<right && nums[left]==nums[left+1])
                        { 
                            left++;
                        }
                        while(left<right && nums[right]==nums[right-1])
                        {
                            right--;
                        }
                        left++;
                        right--;
                    }
                    else if(sum<target)
                    {
                        left++;
                    }
                    else
                    {
                        right--;
                    }
                }
           }
        }
        return result;
    }
};

int main()
{
    Solution s;
    int n, target;

    std::cout << "Enter array size: ";

    if (!(std::cin >> n) || n < 1 )
    {
        std::cout << "Invalid array size" << std::endl;
        return 1;
    }

    std::vector<int> nums(n);

    std::cout << "Enter array elements: ";

    for (int i = 0; i < n; i++)
    {
        if (!(std::cin >> nums[i]) ||nums[i] < -1000000000 ||nums[i] > 1000000000)
        {
            std::cout << "Invalid element at index " << i << std::endl;
            return 1;
        }
    }

    std::cout << "Enter target: ";

    if (!(std::cin >> target) ||target < -1000000000 ||target > 1000000000)
    {
        std::cout << "Invalid target." << std::endl;
        return 1;
    }

    std::vector<std::vector<int>> result = s.fourSum(nums, target);

    std::cout << "Result:" << std::endl;

    if (result.empty())
    {
        std::cout << "[]" << std::endl;
    }

    for (const auto& quadruplet : result)
    {
        std::cout << "[ ";

        for (int num : quadruplet)
        {
            std::cout << num << " ";
        }

        std::cout << "]" << std::endl;
    }

    return 0;
}