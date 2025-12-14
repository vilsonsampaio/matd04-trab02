from node import Node


def fillAuxiliaryTree(node, auxiliaryTree):
  if node is None:
    return

  newNode = Node(node.key)
  auxiliaryTree.insert(newNode)

  fillAuxiliaryTree(node.left, auxiliaryTree)
  fillAuxiliaryTree(node.right, auxiliaryTree)
