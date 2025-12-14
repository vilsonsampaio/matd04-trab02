def getHash(word, NTABHASH):
    sum = 0

    for char in word:
        sum += (ord(char) - ord('a') + 1)

    return sum % NTABHASH
