def getTotalComparisions(node, level):
    if node is None:
        return 0

    leftLevels = getTotalComparisions(node.left, level + 1)
    rightLevels = getTotalComparisions(node.right, level + 1)

    return level + leftLevels + rightLevels
