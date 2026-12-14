def reverse(s):
    n = len(s)
    for i in range(n//2):
        s[i],s[n-1-i] = s[n-1-i],s[i]

    return s
s = ['s','t','r','i','n','g']
print(reverse(s))