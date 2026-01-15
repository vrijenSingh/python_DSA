

class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

def graphCloneRecursive(node:Node)->Node:
    if node is None:
        return None
    map = {}
    return dfs(node, map)


def dfs(node:Node, map:map)->Node:
    if node is None:
        return None
    if map[node.val] is not None:
        return map[node.val]
    map[node.val] = Node(node.val)
    for n in node.neighbors:
        map[n.val].neighbors.append(dfs(n,map))
    return map[node.val]

zero = Node(0)
one = Node(1)
two = Node(2)
three = Node(3)
four = Node(4)

zero.neighbours = [one, four]
one.neighbours = [zero, two]
two.neighbours = [one]
three.neighbours = [four]
four.neighbours = [three, zero]
print("Clone graph")