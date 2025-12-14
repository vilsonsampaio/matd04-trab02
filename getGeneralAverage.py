from getTotalComparisions import getTotalComparisions


def getGeneralAverage(hashTable):
  totalComparisons = 0
  totalNodes = 0

  for tree in hashTable:
    totalComparisons += getTotalComparisions(tree.root, 1)
    totalNodes += tree.totalNodes

  if (totalNodes == 0):
    print("base vazia")
    return

  avg = totalComparisons / totalNodes
  print(f"media de comparacoes geral: {avg}")
