def compress(chars):
    write = 0
    read = 0

    while read < len(chars):
        current_char = chars[read]
        count = 0

        # Count consecutive occurrences
        while read < len(chars) and chars[read] == current_char:
            read += 1
            count += 1

        # Write the character
        chars[write] = current_char
        write += 1

        # Write the count digits if count > 1
        if count > 1:
            for c in str(count):
                chars[write] = c
                write += 1

    return write
chars = ["a", "a", "b", "b", "c", "c", "c"]
print(compress(chars))
   
