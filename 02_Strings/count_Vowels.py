def vowelStrings(words, left, right):
    vowels = {'a', 'e', 'i', 'o', 'u'}

    return sum(
        1 for i in range(left, right + 1)
        if words[i][0] in vowels and words[i][-1] in vowels
    )

words = ["are", "amy", "u"]

print(vowelStrings(words, 0, 2))
