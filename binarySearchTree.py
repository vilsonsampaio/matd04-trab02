class BinarySearchTree:

  def __init__(self):
    self.root = None
    self.totalNodes = 0

  def search(self, x):
    pont = self.root

    while (pont is not None) and (pont.key != x):
      if x < pont.key:
        pont = pont.left
      else:
        pont = pont.right

    return pont

  def insert(self, node):
    parent = None
    pont = self.root

    while (pont is not None):
      parent = pont

      if node.key < pont.key:
        pont = pont.left
      else:
        pont = pont.right

    node.parent = parent

    self.totalNodes += 1

    # empty tree
    if (parent is None):
      self.root = node
      return self.root

    if node.key < parent.key:
      parent.left = node
    else:
      parent.right = node

    return self.root

  def minimum(self, node):
    pont = node

    while pont.left is not None:
      pont = pont.left

    return pont

  def transplant(self, nodeToReplace, replacementNode):
    if nodeToReplace.parent is None:  # is root
      self.root = replacementNode
    elif nodeToReplace == nodeToReplace.parent.left:  # is left child
      nodeToReplace.parent.left = replacementNode
    else:  # is right child
      nodeToReplace.parent.right = replacementNode

    if replacementNode is not None:
      replacementNode.parent = nodeToReplace.parent

    return self.root

  def remove(self, node):
    if node.left is None:  # no left child
      self.transplant(node, node.right)
    elif node.right is None:  # has left child, but not right child
      self.transplant(node, node.left)
    else:  # has both children
      # getting minor node of right subtree
      minorRightNode = self.minimum(node.right)

      # to treat cases when the right child of node has left children
      if minorRightNode.parent != node:
        self.transplant(
            # preventing the loss of possibile right children of minorRightNode
            minorRightNode,
            minorRightNode.right)

        minorRightNode.right = node.right
        minorRightNode.right.parent = minorRightNode

      self.transplant(node, minorRightNode)
      minorRightNode.left = node.left
      minorRightNode.left.parent = minorRightNode

    self.totalNodes = max(0, self.totalNodes - 1)

  def inOrder(self):

    def recursiveInOrder(node):
      if node is not None:
        recursiveInOrder(node.left)
        print(node.key)
        recursiveInOrder(node.right)

    recursiveInOrder(self.root)
