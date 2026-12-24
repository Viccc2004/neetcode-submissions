class Solution:
    def isPalindrome(self, s: str) -> bool:
        P1 = 0
        P2 = len(s)-1
        while P1 < P2:
            while P1 < P2 and s[P1].isalnum() == False:
                P1 += 1
            while P1 < P2 and s[P2].isalnum() == False:
                P2 -= 1
            if s[P1].lower() != s[P2].lower():
                return False
            P1 += 1
            P2 -= 1
        return True
        