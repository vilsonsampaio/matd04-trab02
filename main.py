from binarySearchTree import BinarySearchTree
from insertWord import insertWord
from searchWord import searchWord
from printAlphabetical import printAlphabetical
from getAverageByTree import getAverageByTree
from getGeneralAverage import getGeneralAverage
from getAverageByUniqueTree import getAverageByUniqueTree
from printTree import printTree

NTABHASH = 11
hashTable = [BinarySearchTree() for _ in range(NTABHASH)]

command = input()

while command != "e":

  if command == "i":
    insertWord(hashTable)
  elif command == "c":
    searchWord(hashTable)
  elif command == "o":
    printAlphabetical(hashTable)
  elif command == "a":
    getAverageByTree(hashTable)
  elif command == "g":
    getGeneralAverage(hashTable)
  elif command == "u":
    getAverageByUniqueTree(hashTable)
  elif command == "p":
    printTree(hashTable)

  command = input()
