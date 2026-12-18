def anagrams(s,t):
    if len(s) != len(t):
        return False
    cc = {}
    for char in s:
        cc[char] = cc.get(char,0)+1
    for char in t:
        if char not in cc or cc[char] == 0:
            return False
        cc[char] -=1
    return all(count == 0 for count in cc.values())
s = "anagram"
t = "nagaram"
print(anagrams(s,t))
