# Palindrome Number  (#9)  —  Easy
# https://leetcode.com/problems/palindrome-number/
# Runtime: 11 ms   |   Memory: 19.3 MB
# Language: Python3
# Synced: 2026-11-28 via LeetSync

class Solution:
    def isPalindrome(self, x: int) -> bool:
        q = str(x)
        return (q == q[::-1])
        
