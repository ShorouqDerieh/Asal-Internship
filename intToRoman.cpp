#include <iostream>
#include <string>
#include <vector>
#include <utility>
class Solution {
public:
    std::string intToRoman(int num) {
        std::vector<std::pair<int, std::string>> roman = {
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
        };

        std::string result;
        for (const auto& r : roman) {
            while (num >= r.first) {
                result += r.second;
                num -= r.first;
            }
        }
        return result;
    }
};

int main(){
    Solution solution;
    std::cout << "Enter an integer to convert to Roman numeral: ";
    std::string input;
    std::getline(std::cin, input);
    int num = std::stoi(input);
    std::string romanNumeral = solution.intToRoman(num);
    std::cout << "The Roman numeral for " << num << " is: " << romanNumeral << std::endl;
    return 0;
}