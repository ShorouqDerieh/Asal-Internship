#include <iostream>
#include <string>
#include <string_view>
#include <array>
#include <utility>
class Solution {
public:
    std::string intToRoman(int num)
    {
        static constexpr std::array<std::pair<int, std::string_view>, 13> roman = {{
        {1000, "M"},
        {900, "CM"},
        {500, "D"},
        {400, "CD"},
        {100, "C"},
        {90, "XC"},
        {50, "L"},
        {40, "XL"},
        {10, "X"},
        {9, "IX"},
        {5, "V"},
        {4, "IV"},
        {1, "I"}
        }};

        std::string result;
        for (const auto& r : roman)
        {
            while (num >= r.first)
            {
                result += r.second;
                num -= r.first;
            }
        }

        return result;
    }
};

int main()
{
    std::cout << "Enter an integer to convert to Roman numeral: ";
    std::string input;
    std::getline(std::cin, input);
    int num = std::stoi(input);

    Solution solution;
    std::string romanNumeral = solution.intToRoman(num);
    std::cout << "The Roman numeral for " << num << " is: " << romanNumeral << std::endl;

    return 0;
}