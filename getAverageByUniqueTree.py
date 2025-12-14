from binarySearchTree import BinarySearchTree
from fillAuxiliaryTree import fillAuxiliaryTree
from getTotalComparisions import getTotalComparisions
from node import Node


def getAverageByUniqueTree(hashTable):
  auxiliaryTree = BinarySearchTree()

  for tree in hashTable:
    if (tree.root is not None):
      fillAuxiliaryTree(tree.root, auxiliaryTree)

  if (auxiliaryTree.root is None):
    print("base vazia")
    return

  totalComparisons = getTotalComparisions(auxiliaryTree.root, 1)
  avg = totalComparisons / auxiliaryTree.totalNodes

  print(f"media de comparacoes em uma unica arvore: {avg}")

  del auxiliaryTree
