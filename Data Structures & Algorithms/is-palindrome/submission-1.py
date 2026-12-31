class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(c for c in s.lower() if c.isalnum())
        inversa = "".join(c for c in s[::-1].lower() if c.isalnum())
        return s==inversa