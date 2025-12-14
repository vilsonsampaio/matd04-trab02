from binarySearchTree import BinarySearchTree
from fillAuxiliaryTree import fillAuxiliaryTree



def printAlphabetical(hashTable):
  auxiliaryTree = BinarySearchTree()

  for tree in hashTable:
    if (tree.root is not None):
      fillAuxiliaryTree(tree.root, auxiliaryTree)

  if (auxiliaryTree.root is None):
    print("lista vazia")
    return

  print("palavras em ordem:")
  auxiliaryTree.inOrder()

  del auxiliaryTree
