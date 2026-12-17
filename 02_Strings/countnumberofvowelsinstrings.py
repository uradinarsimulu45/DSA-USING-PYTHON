class Solution(object):
    def vowelStrings(self, words, left, right):
        vowels = {'a', 'e', 'i', 'o', 'u'}

        return sum(
            1 for i in range(left, right + 1)
            if words[i][0] in vowels and words[i][-1] in vowels
        )


words = ["are", "amy", "u"]
left = 0
right = 2

obj = Solution()
print(obj.vowelStrings(words, left, right))