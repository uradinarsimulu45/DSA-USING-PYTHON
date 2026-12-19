def count(words,pref):
    count = 0
    n = len(pref)
    for i in words:
        if i[:n] == pref:
            count += 1
    return count
words = ["pay", "attention", "practice", "attend"]
pref = "at"
print(count(words,pref))