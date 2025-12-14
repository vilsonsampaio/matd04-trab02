from getHash import getHash


def searchWord(hashTable):
  word = input()

  index = getHash(word, len(hashTable))
  tree = hashTable[index]

  if (tree.search(word) is None):
    print(f"palavra inexistente: {word}")
  else:
    print(f"palavra existente: {word}")
