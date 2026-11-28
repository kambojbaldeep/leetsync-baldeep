# Palindrome Number  (#9)  —  Easy
# https://leetcode.com/problems/palindrome-number/
# Runtime: 16 ms   |   Memory: 19.1 MB
# Language: Python3
# Synced: 2026-11-28 via LeetSync

class Solution:
    def isPalindrome(self, x: int) -> bool:
        num = x
        result = 0
        while num>0:
            ld = num % 10
            result = (result * 10) + ld
            num = num // 10
        return x == result

        
        
