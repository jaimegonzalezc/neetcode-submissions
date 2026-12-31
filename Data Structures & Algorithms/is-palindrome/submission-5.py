class Solution:
    def isPalindrome(self, s: str) -> bool:
        #a = "".join(c for c in s.lower() if c.isalnum())
        #return a==a[::-1]
        i=0
        j=len(s)-1
        while i<j:
            while i<j and not self.alnum(s[i]):
                i+=1
            while i<j and not self.alnum(s[j]):
                j-=1
            if s[i].lower()!=s[j].lower(): return False
            i+=1
            j-=1
        return True

    def alnum (self, s: str) -> bool:
        return (ord('A') <= ord(s) <= ord('Z') or
               ord('a') <= ord(s) <= ord('z') or
               ord('0') <= ord(s) <= ord('9'))