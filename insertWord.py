from node import Node
from getHash import getHash


def insertWord(hashTable):
  word = input()
  
  index = getHash(word, len(hashTable))
  tree = hashTable[index]

  if tree.search(word) is not None:
    print(f"palavra existente: {word}")
    return 

  node = Node(word)
  tree.insert(node)
  print(f"palavra inserida: {word}")
