"""
1784. Check if Binary String Has at Most One Segment of Ones
https://leetcode.com/problems/check-if-binary-string-has-at-most-one-segment-of-ones/
"""

# ----------------------------------------------------
# Solution 1: My Approach
# ----------------------------------------------------

class Solution1:
    def checkOnesSegment(self, s: str) -> bool:
        n = len(s)
        continuous_breaked = False

        for i in range(n - 1):
            if s[i] != s[i + 1]:
                if continuous_breaked:
                    return False
                continuous_breaked = True

        return True


# ----------------------------------------------------
# Solution 2: Optimized Pythonic Solution
# ----------------------------------------------------

class Solution2:
    def checkOnesSegment(self, s: str) -> bool:
        return "01" not in s
