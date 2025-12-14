from getTotalComparisions import getTotalComparisions


def getAverageByTree(hashTable):
  index = int(input())
  tree = hashTable[index]

  if (tree.root is None):
    print("arvore vazia")
    return

  totalComparisons = getTotalComparisions(tree.root, 1)
  avg = totalComparisons / tree.totalNodes

  print(f"media de comparacoes na arvore {index}: {avg}")
