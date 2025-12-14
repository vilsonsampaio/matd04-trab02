def getNodeValue(node):
  if (node is None):
    return "nil"
  return node.key


def preOrder(root):
  if root is not None:
    left = getNodeValue(root.left)
    right = getNodeValue(root.right)

    print(f"palavra: {root.key} fesq: {left} fdir: {right}")
    preOrder(root.left)
    preOrder(root.right)


def printTree(hashTable):
  index = int(input())

  Tree = hashTable[index]
  root = Tree.root

  if (root is None):
    print("arvore vazia")
    return

  preOrder(root)
