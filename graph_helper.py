from graph_node import Node
from queue import Queue

def process(node : Node):
    print(node.val)

def dfsiterative(node:Node):
    stack = [] #using list for stack
    stack.append(node)
    process(node)
    node.visited = True
    while stack:
        node = stack.pop()
        #node.visited = True
        for neighbour in node.neighbours:
            if not neighbour.visited:
                stack.append(neighbour)
    
    return
    
def dfsrecursive(node:Node):
    if node.visited:
        return
    process(node)
    node.visited = True
    for neighbour in node.neighbours:
        dfsrecursive(neighbour)

def bfsrecursive(node: Node):
    if node.visited:
        return
    process(node)
    node.visited = True
    for neighbour in node.neighbours:
        bfsrecursive(neighbour)

def bfsiterative(node: Node):
    queue = Queue()
    queue.put(node) 
    process(node)
    while queue:
        node = queue.get()
        process(node)
        #node.visited = True
        for neighbour in node.neighbours:
            if not neighbour.visited:
                queue.put(neighbour)

