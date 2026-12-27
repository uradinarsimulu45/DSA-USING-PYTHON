def isPalindrome(s):
    freq = {}

    for i in s:
        freq[i] = freq.get(i, 0) + 1

    odd = 0

    for i in freq:
        if freq[i] % 2 != 0:
            odd += 1

    return odd <= 1


s = "madam"
print(isPalindrome(s))