class Solution(object):
    def isPalindrome(self, s):
        new_s = ""

        for char in s:
            if char.isalnum():
                new_s += char.lower()

        rev_s = ""

        for c in new_s:
            rev_s = c + rev_s

        return new_s == rev_s


obj = Solution()
s = "madam"
print(obj.isPalindrome(s))